"""5-verdict classifier test for cache_gate.py."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
GATE = REPO / ".claude" / "skills" / "paper-summarize" / "scripts" / "cache_gate.py"


def _sha(s: bytes) -> str:
    return hashlib.sha256(s).hexdigest()


def _make_raw(root: Path, slug: str) -> Path:
    md = root / "papers" / "metadata" / "ICLR" / "2025"
    md.mkdir(parents=True, exist_ok=True)
    p = md / f"{slug}.raw.md"
    p.write_text("---\nvenue: ICLR\nyear: 2025\nvenue_class: whitelist\n---\n", encoding="utf-8")
    return p


def _write_digest(root: Path, topic: str, slug: str, pv: str = "v6") -> str:
    d = root / "papers" / "digest" / topic
    d.mkdir(parents=True, exist_ok=True)
    body = f"---\nprompt_version: {pv}\n---\ndigest body for {slug}\n"
    (d / f"{slug}.digest.md").write_text(body, encoding="utf-8")
    return _sha((d / f"{slug}.digest.md").read_bytes())


def _write_summary(root: Path, topic: str, slug: str, digest_sha: str, pv: str = "v6"):
    s = root / "papers" / "marp-summary" / topic
    s.mkdir(parents=True, exist_ok=True)
    (s / f"{slug}.md").write_text(
        f"---\nsource_digest_sha256: {digest_sha}\nprompt_version: {pv}\n---\nsummary\n",
        encoding="utf-8",
    )


def _run(raw: Path, topic: str, out: Path, root: Path):
    return subprocess.run(
        [sys.executable, str(GATE), "--topic", topic, "--paths", str(raw), "--out", str(out), "--root", str(root)],
        capture_output=True, text=True,
    )


class TestCacheGateVerdicts(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.root = Path(self._td.name)

    def tearDown(self):
        self._td.cleanup()

    def _classify(self, raw: Path, topic: str) -> dict:
        out = self.root / "out.json"
        r = _run(raw, topic, out, self.root)
        self.assertEqual(r.returncode, 0, msg=r.stderr)
        return json.loads(out.read_text())

    def test_hit(self):
        raw = _make_raw(self.root, "paperA")
        sha = _write_digest(self.root, "topic-1", "paperA")
        _write_summary(self.root, "topic-1", "paperA", sha)
        r = self._classify(raw, "topic-1")
        self.assertIn(str(raw), r["hit"])

    def test_stale(self):
        raw = _make_raw(self.root, "paperB")
        _write_digest(self.root, "topic-1", "paperB")
        _write_summary(self.root, "topic-1", "paperB", "DIFFERENT_SHA")
        r = self._classify(raw, "topic-1")
        self.assertIn(str(raw), r["stale"])

    def test_copy_candidate(self):
        raw = _make_raw(self.root, "paperC")
        sha = _write_digest(self.root, "topic-a", "paperC")
        _write_summary(self.root, "topic-a", "paperC", sha)
        # target topic has nothing
        r = self._classify(raw, "topic-b")
        self.assertIn(str(raw), r["copy_candidate"])

    def test_regenerate_required(self):
        raw = _make_raw(self.root, "paperD")
        r = self._classify(raw, "topic-x")
        self.assertIn(str(raw), r["regenerate_required"])

    def test_miss_digest_only(self):
        raw = _make_raw(self.root, "paperE")
        _write_digest(self.root, "topic-a", "paperE")
        # NO summary in any topic
        r = self._classify(raw, "topic-b")
        self.assertIn(str(raw), r["miss_digest_only"])

    def test_legacy_dirs_are_ignored_as_siblings(self):
        raw = _make_raw(self.root, "paperF")
        sha = _write_digest(self.root, "_legacy", "paperF")
        _write_summary(self.root, "_legacy", "paperF", sha)
        r = self._classify(raw, "topic-b")
        self.assertIn(str(raw), r["regenerate_required"])

    def test_target_digest_exists_summary_missing(self):
        """When the target topic has a digest but no summary — miss_digest_only (not regenerate_required)."""
        raw = _make_raw(self.root, "paperG")
        _write_digest(self.root, "topic-target", "paperG")
        r = self._classify(raw, "topic-target")
        self.assertIn(str(raw), r["miss_digest_only"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
