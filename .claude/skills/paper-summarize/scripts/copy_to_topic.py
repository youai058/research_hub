#!/usr/bin/env python3
"""Copy a paper's digest+summary+kg+figures from one topic dir to another.

Updates raw.md frontmatter with digest_topics + summary_topics entries that
carry copied_from + copied_at provenance.

Usage:
    copy_to_topic.py --raw <raw_md> --src-topic <S> --dst-topic <D> [--root <root>]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

KST = timezone(timedelta(hours=9))


def _kst_now_iso() -> str:
    return datetime.now(tz=KST).isoformat(timespec="seconds")


def _papers_root(raw_md: Path, override: Path | None) -> Path:
    if override is not None:
        return override / "papers"
    parts = raw_md.parts
    try:
        idx = parts.index("metadata")
    except ValueError:
        raise SystemExit(f"raw.md not under papers/metadata/: {raw_md}")
    return Path(*parts[:idx])


def _read_field(text: str, key: str) -> str | None:
    m = re.search(rf'^\s*{re.escape(key)}\s*:\s*"?([^"\n]+)"?\s*$', text, re.MULTILINE)
    return m.group(1).strip() if m else None


def _ensure_block_with_entry(header: str, block: str, entry: str) -> str:
    if re.search(rf"^{block}:\n", header, re.MULTILINE):
        return re.sub(
            rf"^({block}:\n(?:  - .*\n(?:    .*\n)*)*)",
            lambda m: m.group(1) + entry,
            header,
            count=1,
            flags=re.MULTILINE,
        )
    return header.rstrip() + f"\n{block}:\n{entry}"


def append_provenance(raw_md: Path, *, src_topic: str, dst_topic: str,
                      digest_sha256: str, source_digest_sha256: str,
                      prompt_version: str) -> None:
    text = raw_md.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        raise SystemExit(f"raw.md missing YAML header: {raw_md}")
    end = text.find("\n---", 3)
    header, body = text[3:end], text[end + 4:]
    now = _kst_now_iso()
    digest_entry = (
        f"  - topic: \"{dst_topic}\"\n"
        f"    copied_from: \"{src_topic}\"\n"
        f"    copied_at: \"{now}\"\n"
        f"    prompt_version: \"{prompt_version}\"\n"
        f"    digest_sha256: \"{digest_sha256}\"\n"
    )
    summary_entry = (
        f"  - topic: \"{dst_topic}\"\n"
        f"    copied_from: \"{src_topic}\"\n"
        f"    copied_at: \"{now}\"\n"
        f"    source_digest_sha256: \"{source_digest_sha256}\"\n"
        f"    prompt_version: \"{prompt_version}\"\n"
    )

    def _has_topic_in_block(block_name: str) -> bool:
        m = re.search(rf"^{block_name}:\n((?:  - .*\n(?:    .*\n)*)*)", header, re.MULTILINE)
        if not m:
            return False
        return re.search(
            rf'^\s*- topic:\s*"?{re.escape(dst_topic)}"?\s*$',
            m.group(1),
            re.MULTILINE,
        ) is not None

    new_header = header
    if not _has_topic_in_block("digest_topics"):
        new_header = _ensure_block_with_entry(new_header, "digest_topics", digest_entry)
    if not _has_topic_in_block("summary_topics"):
        new_header = _ensure_block_with_entry(new_header, "summary_topics", summary_entry)
    raw_md.write_text(f"---{new_header}\n---{body}", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raw", required=True)
    ap.add_argument("--src-topic", required=True)
    ap.add_argument("--dst-topic", required=True)
    ap.add_argument("--root", help="research_hub root override")
    ap.add_argument("--digest-only", action="store_true", help="copy digest only (no summary)")
    args = ap.parse_args()

    raw_md = Path(args.raw).resolve()
    if not raw_md.exists():
        raise SystemExit(f"raw.md missing: {raw_md}")
    if args.src_topic == args.dst_topic:
        raise SystemExit("src-topic == dst-topic: nothing to copy")
    papers_root = _papers_root(raw_md, Path(args.root).resolve() if args.root else None)
    slug = raw_md.name[: -len(".raw.md")] if raw_md.name.endswith(".raw.md") else raw_md.stem

    src_summary = papers_root / "marp-summary" / args.src_topic / f"{slug}.md"
    src_digest = papers_root / "digest" / args.src_topic / f"{slug}.digest.md"
    if not src_digest.exists():
        raise SystemExit(f"source digest missing: {src_digest}")
    if not args.digest_only and not src_summary.exists():
        raise SystemExit(f"source summary missing: {src_summary}")

    dst_summary_dir = papers_root / "marp-summary" / args.dst_topic
    dst_digest_dir = papers_root / "digest" / args.dst_topic
    dst_summary_dir.mkdir(parents=True, exist_ok=True)
    dst_digest_dir.mkdir(parents=True, exist_ok=True)

    # digest + skeleton
    shutil.copy2(src_digest, dst_digest_dir / src_digest.name)
    sk = src_digest.with_name(f"{slug}.kg.skeleton.json")
    if sk.exists():
        shutil.copy2(sk, dst_digest_dir / sk.name)

    digest_sha = hashlib.sha256(src_digest.read_bytes()).hexdigest()
    src_digest_text = src_digest.read_text(encoding="utf-8", errors="replace")
    prompt_version = _read_field(src_digest_text, "prompt_version") or "v6"
    source_digest_sha256 = digest_sha

    if not args.digest_only:
        shutil.copy2(src_summary, dst_summary_dir / src_summary.name)
        kg = src_summary.with_name(f"{slug}.kg.json")
        if kg.exists():
            shutil.copy2(kg, dst_summary_dir / kg.name)
        fig_dir = src_summary.parent / ".figure_cache"
        if fig_dir.is_dir():
            dst_fig = dst_summary_dir / ".figure_cache"
            dst_fig.mkdir(exist_ok=True)
            for fig in fig_dir.glob(f"{slug}__fig*.png"):
                shutil.copy2(fig, dst_fig / fig.name)
        src_sha_field = _read_field(src_summary.read_text(encoding="utf-8"), "source_digest_sha256")
        if src_sha_field:
            source_digest_sha256 = src_sha_field

    append_provenance(
        raw_md,
        src_topic=args.src_topic,
        dst_topic=args.dst_topic,
        digest_sha256=digest_sha,
        source_digest_sha256=source_digest_sha256,
        prompt_version=prompt_version,
    )
    print(json.dumps({
        "slug": slug,
        "src_topic": args.src_topic,
        "dst_topic": args.dst_topic,
        "digest_only": args.digest_only,
    }), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
