"""Unit tests for migrate_papers_to_topic_layout.py."""
from __future__ import annotations

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
SCRIPT = REPO / ".claude" / "scripts" / "migrate_papers_to_topic_layout.py"


def _load():
    spec = importlib.util.spec_from_file_location("migrate_mod", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["migrate_mod"] = mod
    spec.loader.exec_module(mod)
    return mod


class TestBuildTopicIndex(unittest.TestCase):
    def test_parses_runs_and_first_match_wins(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            topics_dir = Path(td) / "topics"
            topics_dir.mkdir()
            (topics_dir / "2026-04-19_slotgcg.md").write_text(
                "---\nslug: 2026-04-19_slotgcg\n---\n\n## Runs\n"
                "- 2026-04-19T21:18:21+09:00 — scanned 1, accepted 1 (threshold 4.0) [slotgcg-paper, shared-paper]\n"
            )
            (topics_dir / "2026-05-11_cross.md").write_text(
                "---\nslug: 2026-05-11_cross\n---\n\n## Runs\n"
                "- 2026-05-11T11:14:01+09:00 — scanned 300, accepted 19 (threshold 3.0) [cross-paper, shared-paper]\n"
            )
            idx = m.build_topic_index(topics_dir)
        self.assertEqual(idx["slotgcg-paper"], "2026-04-19_slotgcg")
        self.assertEqual(idx["cross-paper"], "2026-05-11_cross")
        # shared-paper: first-match wins (slotgcg file is created/sorted first by name)
        self.assertEqual(idx["shared-paper"], "2026-04-19_slotgcg")


import json


class TestClassifyFiles(unittest.TestCase):
    def _make_paper(self, root: Path, venue: str, year: str, slug: str):
        meta_dir = root / "papers" / "metadata" / venue / year
        meta_dir.mkdir(parents=True, exist_ok=True)
        (meta_dir / f"{slug}.raw.md").write_text(
            f"---\ntitle: t\nvenue: {venue}\nyear: {year}\nvenue_class: whitelist\n---\nbody\n"
        )
        sd = root / "papers" / "marp-summary" / venue / year
        sd.mkdir(parents=True, exist_ok=True)
        (sd / f"{slug}.md").write_text("---\nsource_digest_sha256: deadbeef\nprompt_version: v6\n---\nsummary\n")
        (sd / f"{slug}.kg.json").write_text("{\"nodes\": [], \"edges\": []}\n")
        dd = root / "papers" / "digest" / venue / year
        dd.mkdir(parents=True, exist_ok=True)
        (dd / f"{slug}.digest.md").write_text("---\nprompt_version: v6\n---\ndigest\n")

    def test_classifies_files_into_owning_topic_and_legacy(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self._make_paper(root, "ICLR", "2025", "owned-paper")
            self._make_paper(root, "ICLR", "2025", "orphan-paper")
            (root / "research" / "topics").mkdir(parents=True)
            (root / "research" / "topics" / "2026-05-11_cross.md").write_text(
                "## Runs\n- ts — accepted [owned-paper]\n"
            )
            plan = m.classify_files(root)
        owned = [p for p in plan if p["paper_slug"] == "owned-paper"]
        orphan = [p for p in plan if p["paper_slug"] == "orphan-paper"]
        self.assertTrue(owned)
        self.assertEqual(owned[0]["target_topic"], "2026-05-11_cross")
        self.assertTrue(orphan)
        self.assertIsNone(orphan[0]["target_topic"])

    def test_append_frontmatter_entries(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td) / "p.raw.md"
            raw.write_text("---\ntitle: t\nvenue: ICLR\n---\nbody\n")
            m.append_frontmatter_entries(
                raw,
                topic="2026-05-11_cross",
                digest_sha256="ab12",
                source_digest_sha256="ab12",
                digest_prompt_version="v6",
                summary_prompt_version="v6",
                digest_generated_at="2026-05-12T10:00:00+09:00",
                summary_generated_at="2026-05-12T10:00:00+09:00",
            )
            text = raw.read_text()
        self.assertIn("digest_topics:", text)
        self.assertIn("summary_topics:", text)
        self.assertIn("2026-05-11_cross", text)
        self.assertIn("digest_sha256: \"ab12\"", text)

    def test_append_is_idempotent_and_accumulates(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td) / "p.raw.md"
            raw.write_text("---\ntitle: t\n---\nbody\n")
            # Double-call with the same topic must not duplicate
            for _ in range(2):
                m.append_frontmatter_entries(
                    raw,
                    topic="t1",
                    digest_sha256="d1",
                    source_digest_sha256="s1",
                    digest_prompt_version="v6",
                    summary_prompt_version="v6",
                    digest_generated_at="G1",
                    summary_generated_at="G1",
                )
            # Second topic appends without disturbing the first
            m.append_frontmatter_entries(
                raw,
                topic="t2",
                digest_sha256="d2",
                source_digest_sha256="s2",
                digest_prompt_version="v7",
                summary_prompt_version="v7",
                digest_generated_at="G2",
                summary_generated_at="G2",
            )
            text = raw.read_text()
        # Each topic appears twice (once in digest_topics, once in summary_topics)
        self.assertEqual(text.count('topic: "t1"'), 2)
        self.assertEqual(text.count('topic: "t2"'), 2)
        # Blocks are created exactly once
        self.assertEqual(text.count("digest_topics:"), 1)
        self.assertEqual(text.count("summary_topics:"), 1)


class TestApplyPlan(unittest.TestCase):
    def test_moves_owned_files_into_topic_dir_and_orphan_into_legacy(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # owned paper
            md = root / "papers" / "metadata" / "ICLR" / "2025"
            md.mkdir(parents=True)
            (md / "owned.raw.md").write_text("---\nvenue: ICLR\nyear: 2025\nvenue_class: whitelist\n---\n")
            sd = root / "papers" / "marp-summary" / "ICLR" / "2025"
            sd.mkdir(parents=True)
            (sd / "owned.md").write_text("---\nsource_digest_sha256: aa\nprompt_version: v6\n---\n")
            dd = root / "papers" / "digest" / "ICLR" / "2025"
            dd.mkdir(parents=True)
            (dd / "owned.digest.md").write_text("---\nprompt_version: v6\n---\n")
            # orphan paper (no metadata)
            (sd / "orphan.md").write_text("---\nsource_digest_sha256: bb\n---\n")
            # topic log
            (root / "research" / "topics").mkdir(parents=True)
            (root / "research" / "topics" / "2026-05-11_cross.md").write_text(
                "## Runs\n- ts — accepted [owned]\n"
            )
            plans = m.classify_files(root)
            m.apply_plan(root, plans)
            self.assertTrue((root / "papers" / "marp-summary" / "2026-05-11_cross" / "owned.md").exists())
            self.assertTrue((root / "papers" / "digest" / "2026-05-11_cross" / "owned.digest.md").exists())
            self.assertTrue((root / "papers" / "marp-summary" / "_legacy" / "ICLR__2025__orphan.md").exists())
            self.assertFalse((root / "papers" / "marp-summary" / "ICLR" / "2025" / "owned.md").exists())
            # raw.md got frontmatter entries
            raw_text = (md / "owned.raw.md").read_text()
            self.assertIn("summary_topics:", raw_text)
            self.assertIn("2026-05-11_cross", raw_text)

    def test_refuses_overwrite_at_destination(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # owned paper
            sd = root / "papers" / "marp-summary" / "ICLR" / "2025"
            sd.mkdir(parents=True)
            (sd / "owned.md").write_text("---\nsource_digest_sha256: aa\nprompt_version: v6\n---\n")
            dd = root / "papers" / "digest" / "ICLR" / "2025"
            dd.mkdir(parents=True)
            (dd / "owned.digest.md").write_text("---\nprompt_version: v6\n---\n")
            (root / "research" / "topics").mkdir(parents=True)
            (root / "research" / "topics" / "2026-05-11_cross.md").write_text(
                "## Runs\n- ts — accepted [owned]\n"
            )
            # pre-existing collision at destination
            dst_topic_dir = root / "papers" / "marp-summary" / "2026-05-11_cross"
            dst_topic_dir.mkdir(parents=True)
            (dst_topic_dir / "owned.md").write_text("colliding content")
            plans = m.classify_files(root)
            with self.assertRaises(SystemExit):
                m.apply_plan(root, plans)
            # source file must still exist (no move happened before crash)
            self.assertTrue((sd / "owned.md").exists())

    def test_cleanup_removes_hidden_cache_when_empty(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sd = root / "papers" / "marp-summary" / "ICLR" / "2025"
            sd.mkdir(parents=True)
            (sd / "owned.md").write_text("---\nsource_digest_sha256: aa\nprompt_version: v6\n---\n")
            (sd / ".figure_cache").mkdir()
            (sd / ".figure_cache" / "owned__fig1.png").write_bytes(b"PNG")
            dd = root / "papers" / "digest" / "ICLR" / "2025"
            dd.mkdir(parents=True)
            (dd / "owned.digest.md").write_text("---\nprompt_version: v6\n---\n")
            (dd / ".pdf_cache").mkdir()
            (dd / ".pdf_cache" / "owned.pdf").write_bytes(b"%PDF")
            (root / "research" / "topics").mkdir(parents=True)
            (root / "research" / "topics" / "2026-05-11_cross.md").write_text(
                "## Runs\n- ts — accepted [owned]\n"
            )
            plans = m.classify_files(root)
            m.apply_plan(root, plans)
        # year_dir and venue_dir both gone
            self.assertFalse(sd.exists(), "year dir should be removed")
            self.assertFalse(sd.parent.exists(), "venue dir should be removed")
            self.assertFalse(dd.exists(), "year dir should be removed")
            self.assertFalse(dd.parent.exists(), "venue dir should be removed")

    def test_apply_plan_with_no_digest_root(self):
        m = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            # marp-summary only; digest root absent
            sd = root / "papers" / "marp-summary" / "ICLR" / "2025"
            sd.mkdir(parents=True)
            (sd / "owned.md").write_text("---\nsource_digest_sha256: aa\nprompt_version: v6\n---\n")
            (root / "research" / "topics").mkdir(parents=True)
            (root / "research" / "topics" / "2026-05-11_cross.md").write_text(
                "## Runs\n- ts — accepted [owned]\n"
            )
            plans = m.classify_files(root)
            # should NOT crash with FileNotFoundError
            m.apply_plan(root, plans)
            self.assertTrue((root / "papers" / "marp-summary" / "2026-05-11_cross" / "owned.md").exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
