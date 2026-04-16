#!/usr/bin/env python3
"""Tests for paper-summarizer token optimization (2026-04-17).

Run: conda run -n LLDM python -m pytest .claude/tests/test_summarizer_optimization.py -v
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent  # research_hub/
sys.path.insert(0, str(REPO / ".claude" / "scripts"))

from chunk_helper import chunk_paths


class TestChunkHelper(unittest.TestCase):
    def test_chunk_b5_uneven(self):
        paths = [f"p{i}" for i in range(12)]
        self.assertEqual(
            chunk_paths(paths, batch_size=5),
            [["p0", "p1", "p2", "p3", "p4"],
             ["p5", "p6", "p7", "p8", "p9"],
             ["p10", "p11"]],
        )

    def test_chunk_exact_multiple(self):
        paths = [f"p{i}" for i in range(10)]
        self.assertEqual(
            chunk_paths(paths, batch_size=5),
            [["p0", "p1", "p2", "p3", "p4"],
             ["p5", "p6", "p7", "p8", "p9"]],
        )

    def test_chunk_empty(self):
        self.assertEqual(chunk_paths([], batch_size=5), [])

    def test_chunk_single_batch(self):
        self.assertEqual(
            chunk_paths(["a", "b"], batch_size=5),
            [["a", "b"]],
        )

    def test_chunk_default_b5(self):
        # Default batch_size must be 5 per spec §3.4.
        paths = [f"p{i}" for i in range(7)]
        self.assertEqual(len(chunk_paths(paths)), 2)
        self.assertEqual(len(chunk_paths(paths)[0]), 5)

    def test_chunk_invalid_batch_size(self):
        with self.assertRaises(ValueError):
            chunk_paths(["a"], batch_size=0)
        with self.assertRaises(ValueError):
            chunk_paths(["a"], batch_size=-1)


if __name__ == "__main__":
    unittest.main()
