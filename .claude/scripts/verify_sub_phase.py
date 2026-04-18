#!/usr/bin/env python3
"""verify_sub_phase.py — SSOT artifact verifier for research_hub Phase C sub-phases.

Role
----
Each sub-phase agent (A-1, A-1.5, A-2, A-3, A-4, B-1, B-2-critic, B-2-codex,
E-1, E-2, E-3, F-1, F-2) produces artifacts that the dispatch loop must verify
before proceeding to the next sub-phase.  This script is that single verification
point — every check lives here, not scattered across command prompts.

E-3 / F-2 reject contract
--------------------------
A codex-reviewer "reject" verdict is a *content* decision, not a process error.
When this script detects a reject, it exits 0 and writes the verdict to stdout so
the dispatch loop can read it and decide whether to retry.  Only missing or
malformed artifacts (process errors) produce a non-zero exit code.

Usage
-----
  python verify_sub_phase.py snapshot <sub_phase_id> --slug <slug> [--stage-version N] [--batch-i N]
  python verify_sub_phase.py verify   <sub_phase_id> --slug <slug> [--stage-version N] [--batch-i N]

RESEARCH_HUB_ROOT env var overrides the default repo-root detection (same
convention as .claude/hooks/inject_lessons.sh).
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


def _root() -> Path:
    """Return repo root: RESEARCH_HUB_ROOT env override or two levels up from this file."""
    env_val = os.environ.get("RESEARCH_HUB_ROOT")
    if env_val:
        return Path(env_val)
    return Path(__file__).resolve().parents[2]


# SUB_PHASES will be populated in Task 2+.
# Each entry: { "snapshot": <callable>, "verify": <callable> }
SUB_PHASES: dict[str, dict] = {}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="verify_sub_phase",
        description="Snapshot or verify Phase C sub-phase artifacts.",
    )
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    for cmd_name in ("snapshot", "verify"):
        sub = subparsers.add_parser(cmd_name, help=f"{cmd_name} artifacts for a sub-phase")
        sub.add_argument("sub_phase_id", help="Sub-phase ID (e.g. A-1, B-2-critic)")
        sub.add_argument("--slug", required=True, help="Topic/experiment slug")
        sub.add_argument("--stage-version", type=int, default=None, help="Stage version number")
        sub.add_argument("--batch-i", type=int, default=None, help="Batch index (0-based)")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.sub_phase_id not in SUB_PHASES:
        known = list(SUB_PHASES.keys())
        print(
            f"unknown sub_phase '{args.sub_phase_id}' (known: {known})",
            file=sys.stderr,
        )
        return 2

    # Dispatch stubbed — will be wired up in later tasks.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
