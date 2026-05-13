"""Test that copy_to_topic.py copies summary+digest+kg+figures and updates raw.md."""
from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO / ".claude" / "skills" / "paper-summarize" / "scripts" / "copy_to_topic.py"


class TestCopyToTopic(unittest.TestCase):
    def _setup(self, root: Path):
        slug = "paper-x"
        # raw.md
        md = root / "papers" / "metadata" / "ICLR" / "2025"
        md.mkdir(parents=True)
        raw = md / f"{slug}.raw.md"
        raw.write_text("---\nvenue: ICLR\nyear: 2025\nvenue_class: whitelist\n---\nbody\n")
        # src topic
        sa = root / "papers" / "marp-summary" / "topic-a"
        sa.mkdir(parents=True)
        (sa / f"{slug}.md").write_text("---\nsource_digest_sha256: aabbcc\nprompt_version: v6\n---\nsummary\n")
        (sa / f"{slug}.kg.json").write_text("{\"nodes\":[],\"edges\":[]}\n")
        (sa / ".figure_cache").mkdir()
        (sa / ".figure_cache" / f"{slug}__fig1.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        da = root / "papers" / "digest" / "topic-a"
        da.mkdir(parents=True)
        digest = da / f"{slug}.digest.md"
        digest.write_text("---\nprompt_version: v6\n---\ndigest\n")
        (da / f"{slug}.kg.skeleton.json").write_text("{}\n")
        return raw, slug

    def test_copy_creates_files_and_appends_frontmatter(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            raw, slug = self._setup(root)
            r = subprocess.run(
                [sys.executable, str(SCRIPT),
                 "--raw", str(raw),
                 "--src-topic", "topic-a",
                 "--dst-topic", "topic-b",
                 "--root", str(root)],
                capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, msg=r.stderr)
            ms = root / "papers" / "marp-summary" / "topic-b"
            ds = root / "papers" / "digest" / "topic-b"
            self.assertTrue((ms / f"{slug}.md").exists())
            self.assertTrue((ms / f"{slug}.kg.json").exists())
            self.assertTrue((ms / ".figure_cache" / f"{slug}__fig1.png").exists())
            self.assertTrue((ds / f"{slug}.digest.md").exists())
            self.assertTrue((ds / f"{slug}.kg.skeleton.json").exists())
            raw_text = raw.read_text()
            self.assertIn("summary_topics:", raw_text)
            self.assertIn("topic: \"topic-b\"", raw_text)
            self.assertIn("copied_from: \"topic-a\"", raw_text)

    def test_copy_is_idempotent_on_rerun(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            raw, slug = self._setup(root)
            for _ in range(2):
                r = subprocess.run(
                    [sys.executable, str(SCRIPT),
                     "--raw", str(raw),
                     "--src-topic", "topic-a",
                     "--dst-topic", "topic-b",
                     "--root", str(root)],
                    capture_output=True, text=True,
                )
                self.assertEqual(r.returncode, 0, msg=r.stderr)
            raw_text = raw.read_text()
            # exactly one entry per block (not two)
            self.assertEqual(raw_text.count('topic: "topic-b"'), 2,  # one in digest_topics, one in summary_topics
                             msg=f"duplicate entries on re-run:\n{raw_text}")
            self.assertEqual(raw_text.count("digest_topics:"), 1)
            self.assertEqual(raw_text.count("summary_topics:"), 1)

    def test_copy_writes_copied_at_provenance(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            raw, slug = self._setup(root)
            r = subprocess.run(
                [sys.executable, str(SCRIPT),
                 "--raw", str(raw),
                 "--src-topic", "topic-a",
                 "--dst-topic", "topic-b",
                 "--root", str(root)],
                capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, msg=r.stderr)
            raw_text = raw.read_text()
            self.assertIn("copied_at: \"", raw_text)
            # ISO format substring check (2026-..)
            self.assertRegex(raw_text, r'copied_at: "\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\+09:00"')


if __name__ == "__main__":
    unittest.main(verbosity=2)
