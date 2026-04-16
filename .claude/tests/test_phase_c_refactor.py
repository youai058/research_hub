#!/usr/bin/env python3
"""Refactor invariants for the Phase C dispatch refactor (2026-04-16).

Run: python3 .claude/tests/test_phase_c_refactor.py

This test intentionally fails before the refactor is applied and must pass
when every task in docs/superpowers/plans/2026-04-16-phase-c-dispatch.md is
complete.
"""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent  # research_hub/
AGENTS = REPO / ".claude" / "agents"
SKILLS = REPO / ".claude" / "skills"
COMMANDS = REPO / ".claude" / "commands"
DOCS = REPO / "docs"

PLANNER_AGENTS = [
    "paper-hunter.md",
    "answer-formulator.md",
    "experiment-planner.md",
    "results-analyst.md",
]

STAGE_COMMANDS = {
    "research-papers.md": ["A-1", "A-2", "A-3", "A-4"],
    "research-qa.md": ["B-1", "B-2"],
    "research-experiments.md": ["E-1", "E-2", "E-3"],
    "research-analyze.md": ["F-1", "F-2"],
}


class OrchestratorRemoved(unittest.TestCase):
    def test_orchestrator_agent_file_deleted(self):
        self.assertFalse(
            (AGENTS / "orchestrator.md").exists(),
            ".claude/agents/orchestrator.md must be deleted",
        )

    def test_orchestrate_skill_dir_deleted(self):
        self.assertFalse(
            (SKILLS / "orchestrate").exists(),
            ".claude/skills/orchestrate/ must be deleted recursively",
        )

    def test_no_orchestrator_agent_references_in_commands(self):
        # Commands must not dispatch Agent(subagent_type="orchestrator")
        pat = re.compile(r"subagent[_\s]*type\s*[:=]\s*[\"']?orchestrator", re.I)
        for name in STAGE_COMMANDS:
            text = (COMMANDS / name).read_text(encoding="utf-8")
            self.assertFalse(
                pat.search(text),
                f"{name} must not dispatch the orchestrator agent",
            )

    def test_no_orchestrator_agent_references_in_agents(self):
        # Surviving agents must not delegate to orchestrator
        pat = re.compile(r"subagent[_\s]*type\s*[:=]\s*[\"']?orchestrator", re.I)
        for md in AGENTS.glob("*.md"):
            self.assertFalse(
                pat.search(md.read_text(encoding="utf-8")),
                f"{md.name} must not reference the orchestrator agent",
            )


class PlannerAgentsHaveModeParam(unittest.TestCase):
    """Each of the four planner agents must declare a `mode` parameter."""

    def test_mode_section_present(self):
        for name in PLANNER_AGENTS:
            text = (AGENTS / name).read_text(encoding="utf-8")
            self.assertRegex(
                text,
                r"##\s*Mode\b",
                f"{name} must contain a '## Mode' section",
            )
            self.assertIn(
                "plan-only", text,
                f"{name} must document mode=plan-only",
            )
            self.assertIn(
                "execute", text,
                f"{name} must document mode=execute",
            )


class CommandsDispatchSubphasesAsBackgroundAgents(unittest.TestCase):
    """Each /research-* command owns the Phase C chain and dispatches
    every sub-phase as a separate Agent(..., run_in_background=true)."""

    def test_each_command_mentions_every_subphase(self):
        for name, subphases in STAGE_COMMANDS.items():
            text = (COMMANDS / name).read_text(encoding="utf-8")
            for sp in subphases:
                self.assertIn(
                    sp, text,
                    f"{name} must name sub-phase {sp} explicitly",
                )

    def test_each_command_requires_run_in_background(self):
        for name in STAGE_COMMANDS:
            text = (COMMANDS / name).read_text(encoding="utf-8")
            self.assertIn(
                "run_in_background", text,
                f"{name} must dispatch sub-phase Agents with run_in_background",
            )
            # The refactor mandates bg=true by default for every sub-phase;
            # the literal token "true" must appear near the flag.
            self.assertRegex(
                text,
                r"run_in_background[^\n]{0,40}true",
                f"{name} must set run_in_background: true on sub-phase dispatch",
            )

    def test_papers_still_has_topic_refine_step(self):
        text = (COMMANDS / "research-papers.md").read_text(encoding="utf-8")
        self.assertIn(
            "topic-refine", text,
            "research-papers.md must keep the topic-refine skill step",
        )


class DocsAgentCountConsistent(unittest.TestCase):
    def test_claude_md_says_13_agents(self):
        text = (REPO / "CLAUDE.md").read_text(encoding="utf-8")
        self.assertRegex(
            text,
            r"13\s*에이전트",
            "CLAUDE.md §7 must say '13 에이전트' after orchestrator removal",
        )
        self.assertNotIn(
            "14 에이전트", text,
            "CLAUDE.md must no longer say '14 에이전트'",
        )

    def test_harness_layout_has_13_agents(self):
        text = (DOCS / "harness-layout.md").read_text(encoding="utf-8")
        self.assertNotIn(
            "14 에이전트", text,
            "docs/harness-layout.md must no longer claim 14 agents",
        )
        self.assertNotRegex(
            text,
            r"(?mi)^\s*[\|\-]?\s*orchestrator\b",
            "docs/harness-layout.md must not list the orchestrator agent",
        )

    def test_lesson_appended(self):
        text = (DOCS / "lessons.md").read_text(encoding="utf-8")
        self.assertIn(
            "Phase C subagent dispatch", text,
            "docs/lessons.md must record the new bg-default lesson",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
