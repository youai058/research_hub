"""Tests for .claude/scripts/verify_sub_phase.py — Task 1/13: unknown guard."""

import os
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify_sub_phase.py"


def run(args, root, check=False):
    env = os.environ.copy()
    env["RESEARCH_HUB_ROOT"] = str(root)
    return subprocess.run(
        [sys.executable, str(SCRIPT)] + args,
        capture_output=True,
        text=True,
        env=env,
        check=check,
    )


def test_T8_unknown_sub_phase(tmp_path):
    result = run(["verify", "BOGUS", "--slug", "x"], tmp_path)
    assert result.returncode == 2
    assert "unknown sub_phase" in result.stderr.lower()
