#!/usr/bin/env python3
"""One-shot migration: papers/{digest,marp-summary}/<V>/<Y>/ → <topic-slug>/.

Default mode is --dry-run (prints planned moves only). Use --apply to mutate.

Algorithm (high level):
  1. Build topic_index from research/topics/*.md accepted-slug lists.
  2. For each existing summary/digest file under venue/year, look up its
     owning topic; if found, move into <topic-slug>/, else into _legacy/.
  3. For moved files, append digest_topics / summary_topics entries to the
     paper's raw.md frontmatter.
  4. Clean up empty venue/year directories.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

KST = timezone(timedelta(hours=9))

ACCEPTED_RE = re.compile(r"\[([^\]]+)\]\s*$", re.MULTILINE)
SLUG_SPLIT_RE = re.compile(r"\s*,\s*")


def build_topic_index(topics_dir: Path) -> dict[str, str]:
    """Parse research/topics/*.md → {paper_slug: owning_topic_slug}.

    First-match wins (files iterated in sorted name order, which is
    chronological by `YYYY-MM-DD_` prefix).
    """
    index: dict[str, str] = {}
    for topic_md in sorted(topics_dir.glob("*.md")):
        topic_slug = topic_md.stem
        text = topic_md.read_text(encoding="utf-8", errors="replace")
        for match in ACCEPTED_RE.finditer(text):
            payload = match.group(1)
            for slug in SLUG_SPLIT_RE.split(payload):
                slug = slug.strip()
                if slug and slug not in index:
                    index[slug] = topic_slug
    return index


def classify_files(root: Path) -> list[dict]:
    """Scan existing venue/year files; return list of move plans.

    Each plan dict: {kind: "summary"|"digest", src: Path, paper_slug: str,
                     venue: str, year: str, target_topic: str|None, raw_md: Path|None}
    """
    topic_index = build_topic_index(root / "research" / "topics")
    plans: list[dict] = []

    def _scan(kind: str, base: Path, suffix: str):
        if not base.is_dir():
            return
        for venue_dir in sorted(p for p in base.iterdir() if p.is_dir()):
            if venue_dir.name.startswith("_"):
                continue
            for year_dir in sorted(p for p in venue_dir.iterdir() if p.is_dir()):
                if year_dir.name.startswith("."):
                    continue
                for f in sorted(year_dir.glob(f"*{suffix}")):
                    slug = f.name[: -len(suffix)]
                    raw_md_candidate = root / "papers" / "metadata" / venue_dir.name / year_dir.name / f"{slug}.raw.md"
                    plans.append({
                        "kind": kind,
                        "src": f,
                        "paper_slug": slug,
                        "venue": venue_dir.name,
                        "year": year_dir.name,
                        "target_topic": topic_index.get(slug),
                        "raw_md": raw_md_candidate if raw_md_candidate.exists() else None,
                    })

    _scan("summary", root / "papers" / "marp-summary", ".md")
    _scan("digest", root / "papers" / "digest", ".digest.md")
    return plans


def append_frontmatter_entries(
    raw_md: Path,
    *,
    topic: str,
    digest_sha256: str,
    source_digest_sha256: str,
    digest_prompt_version: str,
    summary_prompt_version: str,
    digest_generated_at: str,
    summary_generated_at: str,
) -> None:
    """Append digest_topics + summary_topics rich entries (idempotent on topic)."""
    text = raw_md.read_text(encoding="utf-8", errors="replace")
    assert text.startswith("---"), f"raw.md missing YAML header: {raw_md}"
    end = text.find("\n---", 3)
    assert end > 0, f"raw.md missing closing '---': {raw_md}"
    header = text[3:end]
    body = text[end + 4:]

    def _has_topic(block_name: str) -> bool:
        m = re.search(rf"^{block_name}:\n((?:  - .*\n(?:    .*\n)*)*)", header, re.MULTILINE)
        if not m:
            return False
        return re.search(
            rf'^\s*- topic:\s*"?{re.escape(topic)}"?\s*$',
            m.group(1),
            re.MULTILINE,
        ) is not None

    src_sha = source_digest_sha256 or "unknown-legacy"
    digest_block = (
        f"  - topic: \"{topic}\"\n"
        f"    generated_at: \"{digest_generated_at}\"\n"
        f"    prompt_version: \"{digest_prompt_version}\"\n"
        f"    digest_sha256: \"{digest_sha256}\"\n"
    )
    summary_block = (
        f"  - topic: \"{topic}\"\n"
        f"    generated_at: \"{summary_generated_at}\"\n"
        f"    source_digest_sha256: \"{src_sha}\"\n"
        f"    prompt_version: \"{summary_prompt_version}\"\n"
    )

    def _ensure_block(header_text: str, block_name: str, entry: str) -> str:
        if re.search(rf"^{block_name}:\n", header_text, re.MULTILINE):
            return re.sub(
                rf"^({block_name}:\n(?:  - .*\n(?:    .*\n)*)*)",
                lambda m: m.group(1) + entry,
                header_text,
                count=1,
                flags=re.MULTILINE,
            )
        return header_text.rstrip() + f"\n{block_name}:\n{entry}"

    new_header = header
    if not _has_topic("digest_topics"):
        new_header = _ensure_block(new_header, "digest_topics", digest_block)
    if not _has_topic("summary_topics"):
        new_header = _ensure_block(new_header, "summary_topics", summary_block)

    raw_md.write_text(f"---{new_header}\n---{body}", encoding="utf-8")


def _kst_iso(epoch: float) -> str:
    return datetime.fromtimestamp(epoch, tz=KST).isoformat(timespec="seconds")


def _sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _parse_field(text: str, key: str) -> str | None:
    m = re.search(rf'^\s*{re.escape(key)}\s*:\s*"?([^"\n]+)"?\s*$', text, re.MULTILINE)
    return m.group(1).strip() if m else None


def apply_plan(root: Path, plans: list[dict]) -> dict:
    """Execute the moves. Return summary dict."""
    summary_root = root / "papers" / "marp-summary"
    digest_root = root / "papers" / "digest"
    moved: list[str] = []
    orphaned: list[str] = []
    frontmatter_updates: dict[Path, dict] = {}

    for plan in plans:
        kind = plan["kind"]
        src = plan["src"]
        slug = plan["paper_slug"]
        venue = plan["venue"]
        year = plan["year"]
        target_topic = plan["target_topic"]
        raw_md = plan["raw_md"]

        if target_topic:
            dst_dir = (summary_root if kind == "summary" else digest_root) / target_topic
            dst_dir.mkdir(parents=True, exist_ok=True)
            dst = dst_dir / src.name
            if dst.exists():
                raise SystemExit(f"refuse to overwrite {dst} during migration (src={src})")
            shutil.move(str(src), str(dst))
            moved.append(str(dst))
            # Companion files
            if kind == "summary":
                kg_src = src.with_name(f"{slug}.kg.json")
                if kg_src.exists():
                    shutil.move(str(kg_src), str(dst_dir / kg_src.name))
                fig_src_dir = src.parent / ".figure_cache"
                if fig_src_dir.is_dir():
                    fig_dst = dst_dir / ".figure_cache"
                    fig_dst.mkdir(exist_ok=True)
                    for fig in fig_src_dir.glob(f"{slug}__fig*.png"):
                        shutil.move(str(fig), str(fig_dst / fig.name))
            else:  # digest
                sk_src = src.with_name(f"{slug}.kg.skeleton.json")
                if sk_src.exists():
                    shutil.move(str(sk_src), str(dst_dir / sk_src.name))
                pdf_src_dir = src.parent / ".pdf_cache"
                if pdf_src_dir.is_dir():
                    pdf = pdf_src_dir / f"{slug}.pdf"
                    if pdf.exists():
                        pdf_dst = dst_dir / ".pdf_cache"
                        pdf_dst.mkdir(exist_ok=True)
                        shutil.move(str(pdf), str(pdf_dst / pdf.name))

            if raw_md is not None:
                entry = frontmatter_updates.setdefault(raw_md, {"topic": target_topic})
                if kind == "digest":
                    entry["digest_sha256"] = _sha256_file(dst)
                    pv = _parse_field(dst.read_text(encoding="utf-8", errors="replace"), "prompt_version")
                    entry["digest_prompt_version"] = pv or "v6"
                    entry["digest_generated_at"] = _kst_iso(dst.stat().st_mtime)
                else:
                    summary_text = dst.read_text(encoding="utf-8", errors="replace")
                    entry["source_digest_sha256"] = _parse_field(summary_text, "source_digest_sha256") or ""
                    entry["summary_prompt_version"] = _parse_field(summary_text, "prompt_version") or "v6"
                    entry["summary_generated_at"] = _kst_iso(dst.stat().st_mtime)
        else:
            legacy_root = (summary_root if kind == "summary" else digest_root) / "_legacy"
            legacy_root.mkdir(parents=True, exist_ok=True)
            new_name = f"{venue}__{year}__{src.name}"
            dst = legacy_root / new_name
            if dst.exists():
                raise SystemExit(f"refuse to overwrite legacy {dst}")
            shutil.move(str(src), str(dst))
            orphaned.append(str(dst))

    # Apply queued frontmatter updates (one per raw.md)
    for raw_md, entry in frontmatter_updates.items():
        append_frontmatter_entries(
            raw_md,
            topic=entry["topic"],
            digest_sha256=entry.get("digest_sha256", ""),
            source_digest_sha256=entry.get("source_digest_sha256", ""),
            digest_prompt_version=entry.get("digest_prompt_version", "v6"),
            summary_prompt_version=entry.get("summary_prompt_version", "v6"),
            digest_generated_at=entry.get("digest_generated_at") or _kst_iso(datetime.now().timestamp()),
            summary_generated_at=entry.get("summary_generated_at") or _kst_iso(datetime.now().timestamp()),
        )

    # Remove now-empty venue/year dirs
    for base in (summary_root, digest_root):
        if not base.is_dir():
            continue
        for venue_dir in list(base.iterdir()):
            if not venue_dir.is_dir() or venue_dir.name.startswith("_"):
                continue
            for year_dir in list(venue_dir.iterdir()):
                if year_dir.is_dir():
                    # Remove now-empty hidden cache subdirs (.figure_cache, .pdf_cache)
                    for sub in list(year_dir.iterdir()):
                        if sub.is_dir() and sub.name.startswith(".") and not any(sub.iterdir()):
                            sub.rmdir()
                    if not any(year_dir.iterdir()):
                        year_dir.rmdir()
            if not any(venue_dir.iterdir()):
                venue_dir.rmdir()

    return {"moved": moved, "orphaned": orphaned}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", help="research_hub root (auto if omitted)")
    ap.add_argument("--apply", action="store_true", help="mutate filesystem (default: dry-run)")
    args = ap.parse_args()
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[2]
    plans = classify_files(root)
    print(f"[migrate] {len(plans)} files in plan", file=sys.stderr)
    owned = [p for p in plans if p["target_topic"]]
    orphans = [p for p in plans if not p["target_topic"]]
    print(f"  - owned (moved to topic dir):  {len(owned)}")
    print(f"  - orphans (moved to _legacy/): {len(orphans)}")
    by_topic: dict[str, int] = {}
    for p in owned:
        by_topic[p["target_topic"]] = by_topic.get(p["target_topic"], 0) + 1
    for topic, n in sorted(by_topic.items()):
        print(f"    {topic}: {n}")
    if not args.apply:
        print("[migrate] dry-run — no filesystem changes. Re-run with --apply to migrate.")
        return 0
    result = apply_plan(root, plans)
    print(f"[migrate] moved={len(result['moved'])} orphaned={len(result['orphaned'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
