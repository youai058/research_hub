# Keyword Group Cap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Cap paper-hunt keyword groups at maximum 2 across all agent/skill documentation.

**Architecture:** Three soft-constraint text edits — no code changes. Update the "2-3" language to "max 2" in paper-hunter agent, paper-hunt skill, and lessons-paper domain doc.

**Tech Stack:** Markdown only.

**Spec:** `docs/superpowers/specs/2026-04-16-keyword-group-cap-design.md`

---

### Task 1: Update paper-hunter agent — keyword group cap

**Files:**
- Modify: `.claude/agents/paper-hunter.md:40-50`

- [ ] **Step 1: Edit the 3종 확장 section to add group cap**

In `.claude/agents/paper-hunter.md`, find line 40:

```markdown
- **키워드 3종 확장 (필수)**: 각 개념 키워드를 PLAN.md에 기재할 때, 반드시 **약어 / 풀네임 / 어순변형** 3종을 개념별 그룹으로 확장한다. 하나라도 빠지면 recall 누락이 발생한다.
```

Replace with:

```markdown
- **키워드 3종 확장 (필수)**: 각 개념 키워드를 PLAN.md에 기재할 때, 반드시 **약어 / 풀네임 / 어순변형** 3종을 개념별 그룹으로 확장한다. 하나라도 빠지면 recall 누락이 발생한다. **keyword group은 최대 2개**까지만 작성한다. 토픽이 3개 이상 축으로 분해 가능하더라도, 가장 핵심적인 2개만 선택한다.
```

- [ ] **Step 2: Verify the edit**

Run: `grep -n "최대 2개" /home/irteam/sw/research_hub/.claude/agents/paper-hunter.md`

Expected: Line 40 matches with "keyword group은 최대 2개".

- [ ] **Step 3: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/agents/paper-hunter.md
git commit -m "docs(paper-hunter): cap keyword groups at max 2"
```

---

### Task 2: Update paper-hunt SKILL.md — keyword strategy section

**Files:**
- Modify: `.claude/skills/paper-hunt/SKILL.md:32`

- [ ] **Step 1: Edit the 키워드 전략 section**

In `.claude/skills/paper-hunt/SKILL.md`, find line 32:

```markdown
- 축 2-3개로 분해하고, 잘 확립된 분야는 canonical 용어 1개 + synonym 정도로 충분.
```

Replace with:

```markdown
- 축 **최대 2개**로 분해하고, 잘 확립된 분야는 canonical 용어 1개 + synonym 정도로 충분.
```

- [ ] **Step 2: Verify the edit**

Run: `grep -n "최대 2개" /home/irteam/sw/research_hub/.claude/skills/paper-hunt/SKILL.md`

Expected: Line 32 matches with "축 **최대 2개**로 분해".

- [ ] **Step 3: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/skills/paper-hunt/SKILL.md
git commit -m "docs(paper-hunt): cap keyword axes at max 2"
```

---

### Task 3: Update lessons-paper.md — recall-first lesson

**Files:**
- Modify: `docs/lessons-paper.md:44`

- [ ] **Step 1: Edit the 2026-04-15 recall-first lesson**

In `docs/lessons-paper.md`, find line 44:

```markdown
- **Rule**: 사용자 narrow topic(예: "LLDM denoising step 순서")을 그대로 `--keywords`로 넣지 말고, 축(모델족/문제/방법)을 분야 canonical 용어(예: `"LLDM" "large language diffusion"`)로 치환해 2-3개 축까지만 유지한다. narrow term은 paper-triage `--topic`에만 남긴다
```

Replace with:

```markdown
- **Rule**: 사용자 narrow topic(예: "LLDM denoising step 순서")을 그대로 `--keywords`로 넣지 말고, 축(모델족/문제/방법)을 분야 canonical 용어(예: `"LLDM" "large language diffusion"`)로 치환해 **최대 2개** 축까지만 유지한다. narrow term은 paper-triage `--topic`에만 남긴다
```

- [ ] **Step 2: Verify the edit**

Run: `grep -n "최대 2개" /home/irteam/sw/research_hub/docs/lessons-paper.md`

Expected: Line 44 matches with "**최대 2개** 축까지만".

- [ ] **Step 3: Commit**

```bash
cd /home/irteam/sw/research_hub
git add docs/lessons-paper.md
git commit -m "docs(lessons-paper): cap keyword axes at max 2"
```
