"""Test that identical Marp summary copies across topics produce one embedding."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
INDEX = REPO / ".claude" / "skills" / "paper-rag" / "scripts" / "index.py"


def _deps():
    try:
        import chromadb  # noqa: F401
        import sentence_transformers  # noqa: F401
        return True
    except Exception:
        return False


@unittest.skipUnless(_deps(), "chromadb + sentence-transformers required (conda env LLDM)")
class TestContentHashDedup(unittest.TestCase):
    def test_identical_files_in_two_topics_yields_one_manifest_entry(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            content = "---\ntitle: t\ntopics: []\n---\n# Body\n\nIdentical content.\n"
            for topic in ("topic-a", "topic-b"):
                d = root / "papers" / "marp-summary" / topic
                d.mkdir(parents=True)
                (d / "paper-x.md").write_text(content)
            (root / "papers" / "vector_db").mkdir(parents=True)
            (root / "research").mkdir()

            import subprocess
            r = subprocess.run(
                [sys.executable, str(INDEX), "--root", str(root), "--rebuild"],
                capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, msg=r.stderr)

            manifest = json.loads((root / "papers" / "vector_db" / "manifest.json").read_text())
            files = manifest.get("files") or manifest  # accept either top-level or nested
            # exactly one entry keyed by content sha (16-hex prefix)
            self.assertEqual(len(files), 1, f"expected 1 dedup entry, got {len(files)}: {list(files)}")
            entry = next(iter(files.values()))
            self.assertEqual(sorted(entry["topics"]), ["topic-a", "topic-b"])
            self.assertEqual(len(entry["all_paths"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
