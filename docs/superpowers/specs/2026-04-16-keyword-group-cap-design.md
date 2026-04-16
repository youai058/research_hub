# Keyword Group Cap: Max 2 Groups

**Date**: 2026-04-16
**Status**: Approved

## Problem

Paper-hunting generates too many diverse keywords. The current documentation allows "2-3 keyword groups (axes)" but in practice 3+ groups produce excessive noise — more false positives for triage to filter, longer hunt runtime, and diminishing recall returns from the third axis onward.

## Decision

Cap keyword groups at **maximum 2** per hunt session. This is a **soft constraint** enforced through agent instructions and documentation only (no code validation).

- The 3-variant expansion within each group (abbreviation / full name / word-order variant) remains unchanged.
- When a topic decomposes into 3+ possible axes, the agent selects the 2 most relevant ones at its discretion.
- No runtime/code-level enforcement — agent judgment is sufficient.

## Changes

Three files updated to replace "2-3" with "max 2":

| File | Section | Before | After |
|---|---|---|---|
| `.claude/agents/paper-hunter.md` | 키워드 3종 확장 | (no explicit group cap) | "keyword group은 **최대 2개**" + guidance for 3+ axis topics |
| `.claude/skills/paper-hunt/SKILL.md` | 키워드 전략 | "축 2-3개로 분해" | "축 **최대 2개**로 분해" |
| `docs/lessons-paper.md` | §2026-04-15 recall-first | "2-3개 축까지만 유지" | "**최대 2개** 축까지만 유지" |

## Impact

- Max keywords per hunt: 2 groups x ~3-4 variants = 6-8 keywords (down from 9-12+)
- No code changes to `hunt.py`
- Existing PLAN.md files are unaffected (historical)
