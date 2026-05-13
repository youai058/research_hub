#!/usr/bin/env python3
"""cache_gate.py v2 — classify raw.md paths into 5 verdicts for topic-scoped layout.

Verdicts:
  hit                  — <topic>/<slug>.md exists AND its source_digest_sha256
                         matches sha256(<topic>/<slug>.digest.md) AND prompt_version matches.
  stale                — <topic>/<slug>.md exists but pair mismatch.
  copy_candidate       — <topic>/<slug>.md missing AND some non-_legacy sibling topic
                         has a valid (summary, digest) pair for the same slug.
  miss_digest_only     — <topic>/<slug>.md missing AND no valid summary anywhere
                         AND some sibling topic has a digest.
  regenerate_required  — none of the above.

Usage:
    python3 cache_gate.py --topic <topic-slug> --paths <raw_md> [<raw_md> ...] \\
            --out <out.json> [--root <papers_root_parent>]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


def _log(msg: str) -> None:
    print(f"[cache_gate] {msg}", file=sys.stderr, flush=True)


def _resolve_slug(raw_md: Path) -> str:
    if raw_md.name.endswith(".raw.md"):
        return raw_md.name[: -len(".raw.md")]
    return raw_md.stem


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


def _digest_prompt_version(digest: Path) -> str | None:
    try:
        text = digest.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None
    return _read_field(text, "prompt_version")


def _summary_cache_fields(summary: Path) -> tuple[str | None, str | None]:
    try:
        text = summary.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return None, None
    return _read_field(text, "source_digest_sha256"), _read_field(text, "prompt_version")


def _validate_pair(summary: Path, digest: Path) -> bool:
    if not summary.exists() or not digest.exists():
        return False
    try:
        d_sha = hashlib.sha256(digest.read_bytes()).hexdigest()
    except Exception:
        return False
    s_sha, s_pv = _summary_cache_fields(summary)
    if not s_sha or s_sha != d_sha:
        return False
    d_pv = _digest_prompt_version(digest)
    # asymmetric: prompt_version mismatch only fails when both sides declare it
    # (missing-on-either-side → pass, for pre-v7 compat)
    if d_pv is not None and s_pv is not None and d_pv != s_pv:
        return False
    return True


def _classify_one(raw_md: Path, topic: str, papers_root: Path) -> str:
    slug = _resolve_slug(raw_md)
    target_summary = papers_root / "marp-summary" / topic / f"{slug}.md"
    target_digest = papers_root / "digest" / topic / f"{slug}.digest.md"

    if target_summary.exists():
        return "hit" if _validate_pair(target_summary, target_digest) else "stale"

    # Sibling scan (exclude target topic + _legacy + hidden)
    summary_root = papers_root / "marp-summary"
    digest_root = papers_root / "digest"
    sibling_summaries = []
    for topic_dir in summary_root.iterdir() if summary_root.is_dir() else []:
        if not topic_dir.is_dir() or topic_dir.name.startswith("_") or topic_dir.name == topic:
            continue
        cand = topic_dir / f"{slug}.md"
        if cand.exists():
            sibling_summaries.append(cand)
    sibling_summaries.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    for s in sibling_summaries:
        d = digest_root / s.parent.name / f"{slug}.digest.md"
        if _validate_pair(s, d):
            return "copy_candidate"

    # digest-only fallback — first check target itself, then siblings
    if target_digest.exists():
        return "miss_digest_only"

    for topic_dir in digest_root.iterdir() if digest_root.is_dir() else []:
        if not topic_dir.is_dir() or topic_dir.name.startswith("_") or topic_dir.name == topic:
            continue
        if (topic_dir / f"{slug}.digest.md").exists():
            return "miss_digest_only"

    return "regenerate_required"


VERDICTS = ("hit", "stale", "copy_candidate", "miss_digest_only", "regenerate_required")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--topic", required=True, help="target topic slug")
    ap.add_argument("--paths", nargs="+", required=True, help="absolute paths to <slug>.raw.md files")
    ap.add_argument("--out", required=True, help="output JSON path")
    ap.add_argument("--root", help="research_hub root (auto-detected from --paths if omitted)")
    args = ap.parse_args()

    root_override = Path(args.root).resolve() if args.root else None
    result: dict[str, list[str]] = {v: [] for v in VERDICTS}
    for p_str in args.paths:
        raw_md = Path(p_str).resolve()
        if not raw_md.exists():
            _log(f"raw.md missing: {raw_md} → regenerate_required")
            result["regenerate_required"].append(str(raw_md))
            continue
        papers_root = _papers_root(raw_md, root_override)
        verdict = _classify_one(raw_md, args.topic, papers_root)
        result[verdict].append(str(raw_md))

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    _log(" ".join(f"{k}={len(v)}" for k, v in result.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
