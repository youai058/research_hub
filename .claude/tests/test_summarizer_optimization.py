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

import json
import subprocess
import textwrap

SKELETON_SCRIPT = (
    REPO / ".claude" / "skills" / "paper-summarize" / "scripts" / "kg_skeleton.py"
)


def _write_digest(tmp_path, body: str, frontmatter: dict) -> Path:
    """Helper — write a fake digest.md with given YAML frontmatter."""
    def _fmt_val(v):
        if isinstance(v, list):
            if not v:
                return "[]"
            return "\n" + "\n".join(f"  - {x!r}" for x in v)
        return f'"{v}"'

    lines = ["---"]
    for k, v in frontmatter.items():
        if isinstance(v, list):
            if not v:
                lines.append(f"{k}: []")
            else:
                lines.append(f"{k}:")
                for item in v:
                    lines.append(f"  - {item!r}")
        else:
            lines.append(f'{k}: "{v}"')
    lines.append("---")
    lines.append(body)
    p = tmp_path / "fake.digest.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    return p


def _run_skeleton(digest_path: Path, out_path: Path, slug: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [
            "python3", str(SKELETON_SCRIPT),
            "--digest", str(digest_path),
            "--slug", slug,
            "--out", str(out_path),
        ],
        capture_output=True, text=True, check=False,
    )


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


class TestKgSkeleton(unittest.TestCase):
    def test_skeleton_minimal(self):
        """Digest without methods/datasets/... → only Paper+Venue nodes."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            digest = _write_digest(tmp, "body text", {
                "source_raw": "/fake/raw.md",
                "source_pdf_sha256": "a" * 64,
                "prompt_version": "v7",
                "slug": "minimal-paper",
                "venue": "ICLR",
                "year": "2025",
                "venue_class": "whitelist",
            })
            out = tmp / "out.kg.json"
            proc = _run_skeleton(digest, out, "minimal-paper")
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            data = json.loads(out.read_text())
            types = sorted({n["type"] for n in data["nodes"]})
            self.assertEqual(types, ["Paper", "Venue"],
                             "minimal digest lacks authors too — skeleton emits only Paper+Venue")
            # No Claim/Result (Claude fills those).
            self.assertNotIn("Claim", types)
            self.assertNotIn("Result", types)

    def test_skeleton_full(self):
        """Digest with all lists → Method/Dataset/Model/Metric nodes + USES_* edges."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            digest = _write_digest(tmp, "body", {
                "source_raw": "/fake/raw.md",
                "source_pdf_sha256": "b" * 64,
                "prompt_version": "v7",
                "slug": "full-paper",
                "venue": "NeurIPS",
                "year": "2024",
                "venue_class": "whitelist",
                "authors": ["Alice Smith", "Bob Lee"],
                "methods": ["MDLM", "AR baseline"],
                "datasets": ["OpenWebText", "LM1B"],
                "models": ["GPT-2 124M"],
                "metrics": ["Perplexity", "Bits-per-token"],
            })
            out = tmp / "out.kg.json"
            proc = _run_skeleton(digest, out, "full-paper")
            self.assertEqual(proc.returncode, 0, msg=proc.stderr)
            data = json.loads(out.read_text())
            types = {n["type"] for n in data["nodes"]}
            self.assertIn("Method", types)
            self.assertIn("Dataset", types)
            self.assertIn("Model", types)
            self.assertIn("Metric", types)
            edge_types = {e["type"] for e in data["edges"]}
            self.assertIn("USES_METHOD", edge_types)
            self.assertIn("USES_DATASET", edge_types)
            self.assertIn("USES_MODEL", edge_types)
            self.assertIn("AUTHORED_BY", edge_types)
            self.assertIn("PUBLISHED_IN", edge_types)

    def test_skeleton_no_claim_no_result(self):
        """Skeleton never emits Claim/Result (those are Claude's job)."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            digest = _write_digest(tmp, "body", {
                "source_raw": "/fake/raw.md",
                "source_pdf_sha256": "c" * 64,
                "prompt_version": "v7",
                "slug": "x",
                "venue": "ICLR", "year": "2025", "venue_class": "whitelist",
                "methods": ["M1"],
            })
            out = tmp / "out.kg.json"
            _run_skeleton(digest, out, "x")
            data = json.loads(out.read_text())
            self.assertFalse(any(n["type"] == "Claim" for n in data["nodes"]))
            self.assertFalse(any(n["type"] == "Result" for n in data["nodes"]))
            self.assertFalse(any(e["type"] == "MAKES_CLAIM" for e in data["edges"]))
            self.assertFalse(any(e["type"] == "REPORTS_RESULT" for e in data["edges"]))
            self.assertFalse(any(e["type"] == "EVIDENCED_BY" for e in data["edges"]))

    def test_skeleton_schema_valid(self):
        """Output JSON passes KGFile Pydantic validation."""
        import tempfile
        sys.path.insert(0, str(REPO / ".claude" / "skills" / "paper-kg" / "scripts"))
        from schema import KGFile  # noqa: E402

        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            digest = _write_digest(tmp, "body", {
                "source_raw": "/fake/raw.md",
                "source_pdf_sha256": "d" * 64,
                "prompt_version": "v7",
                "slug": "sv-paper",
                "venue": "ACL", "year": "2024", "venue_class": "whitelist",
                "authors": ["Carol Chen"],
                "methods": ["MethodA"],
            })
            out = tmp / "out.kg.json"
            _run_skeleton(digest, out, "sv-paper")
            KGFile.model_validate_json(out.read_text())  # must not raise

    def test_skeleton_idempotent(self):
        """Same digest twice → same JSON output."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            digest = _write_digest(tmp, "body", {
                "source_raw": "/fake/raw.md",
                "source_pdf_sha256": "e" * 64,
                "prompt_version": "v7",
                "slug": "idem", "venue": "ICLR", "year": "2025",
                "venue_class": "whitelist",
                "authors": ["D"], "methods": ["M"],
            })
            out1 = tmp / "out1.kg.json"
            out2 = tmp / "out2.kg.json"
            _run_skeleton(digest, out1, "idem")
            _run_skeleton(digest, out2, "idem")
            self.assertEqual(out1.read_text(), out2.read_text())


if __name__ == "__main__":
    unittest.main()
