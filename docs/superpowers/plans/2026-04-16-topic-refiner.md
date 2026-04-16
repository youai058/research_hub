# Topic Refiner Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Insert a Socratic topic-refinement preprocessor at the start of `/research-papers` that emits a structured `topic.json` consumed by paper-hunter, paper-triage, orchestrator, and report_builder.

**Architecture:** Skill-only (main-session interview, no dedicated agent wrapper). One new Python helper (`topic_spec.py` for validate/load/template) with unit tests. Seven existing harness files are edited to consume `topic.json`. No autonomous mode, no Phase-gate changes.

**Tech Stack:** Python 3 (stdlib only — `json`, `argparse`, `pathlib`, `datetime`). Markdown prompts for skill/agent/command. Existing ad-hoc test runner (plain `assert` + `main()` pattern matching `.claude/tests/test_loop_state.py`).

**Spec:** `docs/superpowers/specs/2026-04-16-topic-refiner-design.md`

---

### Task 1: Create `topic_spec.py` — validator, loader, template generator

**Files:**
- Create: `.claude/skills/topic-refine/scripts/topic_spec.py`
- Create: `.claude/tests/test_topic_spec.py`

This Python helper is the only executable code in this plan. It handles three operations:
- `validate <path>` — exit 0 if `topic.json` conforms to schema, exit 2 with a line-per-error message otherwise.
- `get <path> <dotted.field>` — print a single field (e.g. `triage_context.core_question`) to stdout; used by paper-triage to avoid full JSON parsing when only one field is needed.
- `template [--raw-input "<str>"]` — print a skeleton `topic.json` with placeholder values; used by the topic-refine skill as the starting document before the interview fills it in.

- [ ] **Step 1: Write the failing tests**

Create `.claude/tests/test_topic_spec.py`:

```python
#!/usr/bin/env python3
"""Unit tests for topic_spec.py.

Run: python3 .claude/tests/test_topic_spec.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "skills" / "topic-refine" / "scripts" / "topic_spec.py"


def _valid_payload() -> dict:
    return {
        "version": 1,
        "created": "2026-04-16T19:30:00+09:00",
        "raw_input": "Diffusion LLM 분석 논문",
        "refined_topic": "Diffusion LM의 training/sampling 분석 논문 수집",
        "triage_context": {
            "core_question": "Diffusion LM 분석 논문인가?",
            "include": ["Discrete/masked diffusion을 text generation에 적용"],
            "exclude": ["Image/audio diffusion"],
            "signal_methods": ["MDLM", "LLaDA"],
        },
        "keyword_groups": [
            ["diffusion language model", "diffusion LLM"],
            ["discrete diffusion", "masked diffusion"],
        ],
        "scope": {
            "venues": ["NeurIPS", "ICLR"],
            "years": [2026, 2025, 2024],
            "include_arxiv": False,
        },
        "clarity_scores": {"scope": 0.8, "triage": 0.7, "keywords": 0.75},
        "termination_reason": "floor",
        "interview_rounds": 3,
        "interview_log": [],
    }


def _run(args: list[str], stdin: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        text=True,
    )


def test_validate_ok() -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(_valid_payload(), f)
        path = f.name
    res = _run(["validate", path])
    assert res.returncode == 0, f"validate failed: {res.stderr}"


def test_validate_missing_top_level() -> None:
    payload = _valid_payload()
    del payload["triage_context"]
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(payload, f)
        path = f.name
    res = _run(["validate", path])
    assert res.returncode == 2
    assert "triage_context" in res.stderr


def test_validate_bad_clarity_range() -> None:
    payload = _valid_payload()
    payload["clarity_scores"]["scope"] = 1.5
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(payload, f)
        path = f.name
    res = _run(["validate", path])
    assert res.returncode == 2
    assert "scope" in res.stderr


def test_validate_bad_termination_reason() -> None:
    payload = _valid_payload()
    payload["termination_reason"] = "nope"
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(payload, f)
        path = f.name
    res = _run(["validate", path])
    assert res.returncode == 2
    assert "termination_reason" in res.stderr


def test_get_nested_field() -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(_valid_payload(), f)
        path = f.name
    res = _run(["get", path, "triage_context.core_question"])
    assert res.returncode == 0, res.stderr
    assert res.stdout.strip() == "Diffusion LM 분석 논문인가?"


def test_get_list_field_as_jsonl() -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(_valid_payload(), f)
        path = f.name
    res = _run(["get", path, "keyword_groups"])
    assert res.returncode == 0, res.stderr
    # list fields print as JSON so consumers can parse round-trip
    parsed = json.loads(res.stdout)
    assert parsed == [
        ["diffusion language model", "diffusion LLM"],
        ["discrete diffusion", "masked diffusion"],
    ]


def test_template_has_all_required_fields() -> None:
    res = _run(["template", "--raw-input", "foo"])
    assert res.returncode == 0, res.stderr
    tpl = json.loads(res.stdout)
    for key in [
        "version", "created", "raw_input", "refined_topic",
        "triage_context", "keyword_groups", "scope", "clarity_scores",
        "termination_reason", "interview_rounds", "interview_log",
    ]:
        assert key in tpl, f"template missing {key}"
    assert tpl["raw_input"] == "foo"


def main() -> int:
    tests = [
        test_validate_ok,
        test_validate_missing_top_level,
        test_validate_bad_clarity_range,
        test_validate_bad_termination_reason,
        test_get_nested_field,
        test_get_list_field_as_jsonl,
        test_template_has_all_required_fields,
    ]
    for t in tests:
        t()
        print(f"ok  {t.__name__}")
    print(f"{len(tests)} passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
mkdir -p /home/irteam/sw/research_hub/.claude/skills/topic-refine/scripts
cd /home/irteam/sw/research_hub
python3 .claude/tests/test_topic_spec.py
```

Expected: FileNotFoundError or similar (script doesn't exist yet).

- [ ] **Step 3: Implement `topic_spec.py`**

Create `.claude/skills/topic-refine/scripts/topic_spec.py`:

```python
#!/usr/bin/env python3
"""Topic spec validator / loader / template generator.

Used by topic-refine skill (main session) and by paper-triage when given
`--topic-spec <path>`. Schema is defined inline (no jsonschema dep).
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

KST = timezone(timedelta(hours=9))
VALID_TERMINATION = {"floor", "plateau", "ceiling", "user_early_exit"}
REQUIRED_TOP = [
    "version", "created", "raw_input", "refined_topic",
    "triage_context", "keyword_groups", "scope", "clarity_scores",
    "termination_reason", "interview_rounds", "interview_log",
]
REQUIRED_TRIAGE = ["core_question", "include", "exclude", "signal_methods"]
REQUIRED_SCOPE = ["venues", "years", "include_arxiv"]
REQUIRED_CLARITY = ["scope", "triage", "keywords"]


def now_kst_iso() -> str:
    return datetime.now(KST).isoformat(timespec="seconds")


def validate(payload: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    for k in REQUIRED_TOP:
        if k not in payload:
            errs.append(f"missing top-level field: {k}")
    if errs:
        return errs
    if payload["version"] != 1:
        errs.append(f"version must be 1, got {payload['version']!r}")
    tc = payload["triage_context"]
    if not isinstance(tc, dict):
        errs.append("triage_context must be object")
    else:
        for k in REQUIRED_TRIAGE:
            if k not in tc:
                errs.append(f"triage_context missing: {k}")
        for list_key in ["include", "exclude", "signal_methods"]:
            if list_key in tc and not isinstance(tc[list_key], list):
                errs.append(f"triage_context.{list_key} must be array")
    sc = payload["scope"]
    if not isinstance(sc, dict):
        errs.append("scope must be object")
    else:
        for k in REQUIRED_SCOPE:
            if k not in sc:
                errs.append(f"scope missing: {k}")
        if "include_arxiv" in sc and not isinstance(sc["include_arxiv"], bool):
            errs.append("scope.include_arxiv must be boolean")
    cs = payload["clarity_scores"]
    if not isinstance(cs, dict):
        errs.append("clarity_scores must be object")
    else:
        for k in REQUIRED_CLARITY:
            if k not in cs:
                errs.append(f"clarity_scores missing: {k}")
            else:
                v = cs[k]
                if not isinstance(v, (int, float)) or not 0.0 <= v <= 1.0:
                    errs.append(f"clarity_scores.{k} must be 0.0–1.0, got {v!r}")
    if payload["termination_reason"] not in VALID_TERMINATION:
        errs.append(
            f"termination_reason must be one of {sorted(VALID_TERMINATION)}, "
            f"got {payload['termination_reason']!r}"
        )
    kg = payload["keyword_groups"]
    if not isinstance(kg, list) or any(not isinstance(g, list) for g in kg):
        errs.append("keyword_groups must be list of lists of strings")
    elif len(kg) > 2:
        errs.append(f"keyword_groups: max 2 groups allowed, got {len(kg)}")
    return errs


def _get(payload: dict[str, Any], dotted: str) -> Any:
    cur: Any = payload
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        else:
            print(f"[topic_spec] no such field: {dotted}", file=sys.stderr)
            sys.exit(3)
    return cur


def template(raw_input: str) -> dict[str, Any]:
    return {
        "version": 1,
        "created": now_kst_iso(),
        "raw_input": raw_input,
        "refined_topic": "",
        "triage_context": {
            "core_question": "",
            "include": [],
            "exclude": [],
            "signal_methods": [],
        },
        "keyword_groups": [],
        "scope": {
            "venues": ["NeurIPS", "AAAI", "ICLR", "ICML", "ACL", "EMNLP"],
            "years": [],
            "include_arxiv": False,
        },
        "clarity_scores": {"scope": 0.0, "triage": 0.0, "keywords": 0.0},
        "termination_reason": "floor",
        "interview_rounds": 0,
        "interview_log": [],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="topic.json validator/loader/template")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s_val = sub.add_parser("validate", help="Validate topic.json against schema")
    s_val.add_argument("path")

    s_get = sub.add_parser("get", help="Print dotted field from topic.json")
    s_get.add_argument("path")
    s_get.add_argument("field", help="e.g. triage_context.core_question")

    s_tpl = sub.add_parser("template", help="Print blank topic.json template")
    s_tpl.add_argument("--raw-input", default="")

    args = ap.parse_args()

    if args.cmd == "validate":
        try:
            data = json.loads(Path(args.path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"[topic_spec] cannot load {args.path}: {e}", file=sys.stderr)
            return 2
        errs = validate(data)
        if errs:
            for e in errs:
                print(e, file=sys.stderr)
            return 2
        print("ok")
        return 0

    if args.cmd == "get":
        data = json.loads(Path(args.path).read_text(encoding="utf-8"))
        val = _get(data, args.field)
        if isinstance(val, (list, dict)):
            print(json.dumps(val, ensure_ascii=False))
        else:
            print(val)
        return 0

    if args.cmd == "template":
        print(json.dumps(template(args.raw_input), ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
```

Also make it executable:

```bash
chmod +x /home/irteam/sw/research_hub/.claude/skills/topic-refine/scripts/topic_spec.py
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
cd /home/irteam/sw/research_hub
python3 .claude/tests/test_topic_spec.py
```

Expected: `7 passed`.

- [ ] **Step 5: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/skills/topic-refine/scripts/topic_spec.py .claude/tests/test_topic_spec.py
git commit -m "feat(topic-refine): add topic.json validator/loader/template script

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 2: Write `topic-refine` skill — interview protocol

**Files:**
- Create: `.claude/skills/topic-refine/SKILL.md`

This file is the primary instruction manual. The main session reads it when `/research-papers` invokes the skill; Claude then runs the interview loop described here.

- [ ] **Step 1: Create SKILL.md**

Create `.claude/skills/topic-refine/SKILL.md`:

```markdown
---
name: topic-refine
description: "Socratic interview that turns a vague user topic into a structured `topic.json` spec before `/research-papers` Phase A. 3 perspectives (Scope Definer / Keyword Strategist / Triage Sharpener), 2–5 adaptive rounds, floor-rule termination at clarity ≥0.7 on all 3 dimensions. Trigger: '주제 구체화', 'refine topic', '인터뷰'."
---

# Topic Refine Skill

Invoked by the main session (NOT a subagent — requires TUI interactivity) at the very start of `/research-papers`. Transforms the raw `$ARGUMENTS` string into `research/topics/<slug>.topic.json` that paper-hunter, paper-triage, and orchestrator consume downstream.

**Divergent ideation is forbidden.** This skill narrows existing intent; it does not propose new methods, datasets, or research directions.

## Inputs / Outputs

- **Input**: raw user topic string (may be empty — then ask user once; if still empty, abort).
- **Output**: `research/topics/.pending.topic.json` (staging path, renamed to `<slug>.topic.json` after the command's `stage-enter` allocates the slug).

## The 3-Perspective Panel

Every round, Claude chooses 1–3 of these perspectives to ask from. Later rounds typically use fewer (narrowing).

| Perspective | Probes | Sample question stems |
|---|---|---|
| **Scope Definer** | venues, years, `include_arxiv` | "Whitelist 6 venue 전부 대상? NLP vs ML conference 우선이 있나요?" · "연도 범위는 기본 3년 버킷 [today, -1, -2]? 더 과거까지?" · "arXiv preprint까지 포함할까요 (`--include-arxiv`)?" |
| **Keyword Strategist** | which 2 axes, 3-variant expansion | "첫 번째 축은 `<분야명>`으로 보임. 두 번째 축 필요? (예: evaluation / training dynamics / sampling)" · "`<term>`의 약어/풀네임/어순변형 3종 중 누락된 것?" |
| **Triage Sharpener** | core question, include/exclude, signal methods | "이 분야 논문 중 어떤 성격을 원하나요 — survey? 새 method? analysis?" · "명확히 제외할 영역? (예: image diffusion은 text가 아니라 out)" · "Triage가 놓치면 안 되는 landmark method 3–5개는?" |

## Round Flow

```
Round N:
  1. Claude picks 1–3 questions (one per chosen perspective).
  2. Presents them in ONE message, one question per paragraph,
     each labeled with the perspective name.
  3. User answers in free text.
  4. Claude updates its working topic.json draft internally.
  5. Claude scores clarity on 3 dimensions (scope / triage / keywords).
  6. Claude prints: [round N/5] scope=X.XX triage=X.XX keywords=X.XX — MILESTONE
  7. Claude decides: continue or terminate (see Termination).
```

## Clarity Scoring (self-assessment)

Each dimension is 0.0–1.0. Claude judges based on the current topic.json draft:

| Dimension | Ask yourself |
|---|---|
| **scope** | "If I ran `hunt.py` now, do I know venues + years + `--include-arxiv`? Any missing dimension docks 0.3–0.5." |
| **triage** | "If I wrote paper-triage `core_question` + `include` + `exclude` + `signal_methods` now, can it reject an off-topic paper without guessing?" |
| **keywords** | "Do I have ≤2 axes with 3-variant expansion (abbrev / full / word-order), matching the topic's vocabulary?" |

**No weighted aggregate.** Termination is governed purely by the floor rule below.

## Termination (any ONE triggers)

- **Floor**: all 3 dimension scores ≥ 0.7 → `termination_reason: "floor"`
- **Plateau**: 2 consecutive rounds with delta < 0.05 on every dimension → `termination_reason: "plateau"`
- **Ceiling**: round 5 completed → `termination_reason: "ceiling"`
- **User early-exit**: user types `proceed` / `진행` / `done` / `이대로` → `termination_reason: "user_early_exit"`

**Minimum 2 rounds** unless user early-exits. The escape phrases above are **interview-local** — they do not advance the harness Phase B→C gate (that's a separate later prompt after PLAN.md).

## Milestones (display only)

| Milestone | Condition |
|---|---|
| INITIAL | round 1 starting |
| PROGRESS | at least one dimension ≥ 0.5 |
| REFINED | all dimensions ≥ 0.5 |
| READY | termination criteria met |

## Divergence Guard

If the user's answer invites divergence ("재미있는 게 뭐야?", "새로운 방향 제안해줘"), respond:

> "재미있는 주제 추천·새 연구 방향 제안은 이 interview의 역할이 아닙니다 (divergent ideation 금지). 기존에 보고 싶은 방향을 좁히는 단계입니다. 어느 쪽으로 좁히고 싶으신가요?"

Never propose methods, datasets, or evaluation ideas the user has not already mentioned.

## Emitting `topic.json`

On termination:

1. Build the final topic.json dict matching the schema in `scripts/topic_spec.py`.
2. Write to `research/topics/.pending.topic.json` (staging — the slug is not yet allocated at this point; the caller `/research-papers` command renames this file after `stage-enter`).
3. Validate with `python3 .claude/skills/topic-refine/scripts/topic_spec.py validate research/topics/.pending.topic.json` — if exit != 0, report the error list and abort.
4. Print the `refined_topic` + final clarity scores + `termination_reason` for the user.

## Schema (canonical — enforced by topic_spec.py)

See `scripts/topic_spec.py template` for the full blank template. Required top-level fields:

```
version, created, raw_input, refined_topic,
triage_context{core_question, include, exclude, signal_methods},
keyword_groups (≤2 lists of strings),
scope{venues, years, include_arxiv},
clarity_scores{scope, triage, keywords},   # each 0.0–1.0
termination_reason ∈ {floor, plateau, ceiling, user_early_exit},
interview_rounds (int),
interview_log (array of {round, perspectives_used, questions, user_answer, scores_after})
```

## Failure Modes

- User gives empty topic → ask once more; if still empty, abort with "topic required".
- User refuses to answer any question → early-exit with `user_early_exit`, clarity_scores reflect current state (low).
- `topic_spec.py validate` fails → print errors, try once to self-repair the draft, otherwise abort.

## Checklist

- [ ] Minimum 2 rounds unless user early-exits
- [ ] Never propose new research directions
- [ ] Each round's questions are labeled by perspective
- [ ] `[round N/5] scope=X triage=X keywords=X — MILESTONE` printed between rounds
- [ ] Final topic.json passes `topic_spec.py validate` (exit 0)
- [ ] File written to `research/topics/.pending.topic.json` (caller renames)
- [ ] `interview_log` populated with all rounds
```

- [ ] **Step 2: Verify the file was created correctly**

```bash
ls -la /home/irteam/sw/research_hub/.claude/skills/topic-refine/SKILL.md
head -5 /home/irteam/sw/research_hub/.claude/skills/topic-refine/SKILL.md
```

Expected: file exists, starts with `---` frontmatter and `name: topic-refine`.

- [ ] **Step 3: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/skills/topic-refine/SKILL.md
git commit -m "feat(topic-refine): add Socratic interview skill for /research-papers

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 3: Update `paper-triage` SKILL.md — accept `--topic-spec`

**Files:**
- Modify: `.claude/skills/paper-triage/SKILL.md:16` (철학 §Log-but-don't-load line)
- Modify: `.claude/skills/paper-triage/SKILL.md:32-43` (Step 1 — Topic 확정)
- Modify: `.claude/skills/paper-triage/SKILL.md:60-72` (Step 3 — Claude-native scoring, add triage_context interpretation)
- Modify: `.claude/skills/paper-triage/SKILL.md:126-133` (체크리스트)

- [ ] **Step 1: Update Step 1 (Topic 확정) to add `--topic-spec` mode**

In `.claude/skills/paper-triage/SKILL.md`, find the block at lines 32–43:

```markdown
### Step 1 — Topic 확정

우선순위:
1. `--topic-from <slug>` 주어짐 → `python3 topic_log.py load <slug>`로 텍스트 로드 (`--topic`과 **mutually exclusive**)
2. `--topic "<string>"` 주어짐 → 그대로 사용
3. 둘 다 없음 → exit 2

Agent는 topic 텍스트와 함께 slug를 계산:
```bash
python3 .claude/skills/paper-triage/scripts/topic_log.py slug --topic "<string>"
# → 예: lldm-late-step-<8hex>
```
```

Replace with:

```markdown
### Step 1 — Topic 확정

우선순위 (셋 중 정확히 하나):
1. `--topic-spec <path>` 주어짐 → `topic.json` 경로. `topic_spec.py validate <path>` 통과 필수. `refined_topic` + `triage_context`를 추출해 canonical topic으로 사용 (flat string 모드보다 **우선**).
2. `--topic-from <slug>` 주어짐 → `python3 topic_log.py load <slug>`로 텍스트 로드
3. `--topic "<string>"` 주어짐 → 그대로 사용
4. 아무것도 없음 → exit 2

`--topic-spec`과 `--topic`/`--topic-from`은 **mutually exclusive**.

Agent는 topic 텍스트와 함께 slug를 계산:

```bash
# --topic-spec 모드:
python3 .claude/skills/topic-refine/scripts/topic_spec.py get <path> refined_topic
# → slug는 스펙 파일명(<slug>.topic.json)에서 직접 파싱

# --topic 또는 --topic-from 모드:
python3 .claude/skills/paper-triage/scripts/topic_log.py slug --topic "<string>"
# → 예: lldm-late-step-<8hex>
```
```

- [ ] **Step 2: Update Step 3 (Claude-native scoring) to add triage_context interpretation**

In `.claude/skills/paper-triage/SKILL.md`, find the block at lines 69–72 (the "점수 판단 기준" bullets just after the rubric):

```markdown
점수 판단 기준:
- **abstract 전체를 읽는다**. 제목·venue만 보고 판단 금지.
- 애매하면 **낮은 쪽**으로. 주제와 방향이 다른데 키워드만 겹치면 2 이하.
- 주제 텍스트에 명시적 "out of scope" 항목이 있으면 해당 논문은 즉시 0-1.
```

Replace with:

```markdown
점수 판단 기준:
- **abstract 전체를 읽는다**. 제목·venue만 보고 판단 금지.
- 애매하면 **낮은 쪽**으로. 주제와 방향이 다른데 키워드만 겹치면 2 이하.
- 주제 텍스트에 명시적 "out of scope" 항목이 있으면 해당 논문은 즉시 0-1.

**`--topic-spec` 모드 추가 규칙** (구조화된 `triage_context` 입력일 때):

- `core_question`: 이 질문에 "yes, 이 논문이 답한다"고 말할 수 있는가가 primary judgment. Yes → 3+, No → 2 이하.
- `include`: 각 항목은 positive signal. 매치되면 baseline 3.
- `exclude`: 각 항목은 hard veto. 매치되면 **강제로 0–1**. abstract에서 exclude 근거가 보이면 다른 include 신호를 무시한다.
- `signal_methods`: 이 method명이 abstract에 언급되면 +1 bonus (단 core_question 실패면 무효).

`--topic` / `--topic-from` 모드(문자열 topic)에서는 rubric만 적용, 위 구조화 규칙은 무시.
```

- [ ] **Step 3: Update 체크리스트**

In `.claude/skills/paper-triage/SKILL.md`, find the 체크리스트 block at lines 125–133:

```markdown
## 체크리스트

- [ ] `--topic` 또는 `--topic-from` 중 정확히 하나
```

Replace with:

```markdown
## 체크리스트

- [ ] `--topic-spec` / `--topic` / `--topic-from` 중 정확히 하나
- [ ] `--topic-spec`이면 `topic_spec.py validate` 사전 통과
```

- [ ] **Step 4: Verify the edits**

```bash
grep -n "topic-spec" /home/irteam/sw/research_hub/.claude/skills/paper-triage/SKILL.md
```

Expected: at least 5 matches — Step 1 priority list, Step 3 additional rules block, checklist.

- [ ] **Step 5: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/skills/paper-triage/SKILL.md
git commit -m "feat(paper-triage): accept --topic-spec (structured topic.json) input

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 4: Update `paper-triage` agent — document `--topic-spec`

**Files:**
- Modify: `.claude/agents/paper-triage.md:3` (frontmatter description)
- Modify: `.claude/agents/paper-triage.md:22` (핵심 역할 §1)
- Modify: `.claude/agents/paper-triage.md:40-52` (입력/출력 프로토콜)

- [ ] **Step 1: Update the frontmatter description**

In `.claude/agents/paper-triage.md`, line 3:

```markdown
description: 논문 관련도 선별 전문가. paper-hunter가 수집한 raw.md 풀을 현재 연구 주제 대비 abstract로 0-5 점수화하고 threshold/top-n 필터로 summarizer에 넘길 subset만 추린다. 점수화는 Claude 자체 추론(외부 judge 호출 없음). 점수는 runtime only이며 raw.md frontmatter를 미터치한다. 부수 효과로 research/topics/<slug>.md에 이력 append. orchestrator Phase A(논문 수집) 루프에서 hunter와 summarizer 사이에 호출된다. "논문 triage", "relevance 선별", "accepted subset", "abstract 점수화" 관련 요청 시 호출된다.
```

Replace with:

```markdown
description: 논문 관련도 선별 전문가. paper-hunter가 수집한 raw.md 풀을 현재 연구 주제 대비 abstract로 0-5 점수화하고 threshold/top-n 필터로 summarizer에 넘길 subset만 추린다. 점수화는 Claude 자체 추론(외부 judge 호출 없음). 점수는 runtime only이며 raw.md frontmatter를 미터치한다. 토픽 입력은 `--topic-spec <topic.json>` (구조화, topic-refine 스킬 산출) 또는 `--topic "<string>"` / `--topic-from <slug>` 중 하나. 부수 효과로 research/topics/<slug>.md에 이력 append. orchestrator Phase A(논문 수집) 루프에서 hunter와 summarizer 사이에 호출된다. "논문 triage", "relevance 선별", "accepted subset", "abstract 점수화" 관련 요청 시 호출된다.
```

- [ ] **Step 2: Update 핵심 역할 §1 (Topic 확정)**

In `.claude/agents/paper-triage.md`, line 22:

```markdown
1. **Topic 확정**: 호출자(orchestrator 또는 사용자)로부터 `--topic "string"` 또는 `--topic-from <slug>`를 받아 topic 텍스트를 확정한다. 둘 다 없으면 즉시 exit 2.
```

Replace with:

```markdown
1. **Topic 확정**: 호출자(orchestrator 또는 사용자)로부터 `--topic-spec <topic.json>`, `--topic "string"`, 또는 `--topic-from <slug>` 중 정확히 하나를 받는다. 셋 다 없거나 둘 이상 있으면 즉시 exit 2. `--topic-spec` 모드에서는 `topic_spec.py validate`가 사전 통과해야 하며, 점수화는 `triage_context.{core_question,include,exclude,signal_methods}`를 모두 활용한다 (SKILL.md Step 3 추가 규칙).
```

- [ ] **Step 3: Update 입력/출력 프로토콜**

In `.claude/agents/paper-triage.md`, find lines 40–42:

```markdown
- **입력**:
  - `--topic "<한 줄 토픽>"` OR `--topic-from <slug>` (exactly one)
  - `--threshold 3.0` (기본) OR `--top-n N` (상호배타)
```

Replace with:

```markdown
- **입력**:
  - `--topic-spec <path>` OR `--topic "<한 줄 토픽>"` OR `--topic-from <slug>` (exactly one)
  - `--threshold 3.0` (기본) OR `--top-n N` (상호배타)
```

- [ ] **Step 4: Verify the edits**

```bash
grep -n "topic-spec" /home/irteam/sw/research_hub/.claude/agents/paper-triage.md
```

Expected: 3 matches (description, 핵심 역할 §1, 입력/출력).

- [ ] **Step 5: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/agents/paper-triage.md
git commit -m "docs(paper-triage): document --topic-spec mode in agent prompt

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 5: Wire Step 1.5 (topic refinement) into `/research-papers` command

**Files:**
- Modify: `.claude/commands/research-papers.md:12-16` (Step 1 — Preflight; insert new Step 1.5 after)
- Modify: `.claude/commands/research-papers.md:18-30` (Step 2 — Enter the stage; append rename of .pending.topic.json)
- Modify: `.claude/commands/research-papers.md:32-40` (Step 3 — Phase A dispatch; include topic.json path)

- [ ] **Step 1: Insert new Step 1.5 between Step 1 and Step 2**

In `.claude/commands/research-papers.md`, find the block ending at line 16 (end of Step 1):

```markdown
## Step 1 — Preflight (advisory only, not blocking)

Check if a search topic is present. If `$ARGUMENTS` is empty and no `--slug <existing>` flag is given, ask the user for a topic before proceeding.

If `papers/vector_db/manifest.json` already exists with many files, still proceed — `papers` may re-run to extend the corpus.

## Step 2 — Enter the stage (allocate v<N>)
```

Replace with:

```markdown
## Step 1 — Preflight (advisory only, not blocking)

Check if a search topic is present. If `$ARGUMENTS` is empty and no `--slug <existing>` flag is given, ask the user for a topic before proceeding.

If `papers/vector_db/manifest.json` already exists with many files, still proceed — `papers` may re-run to extend the corpus.

## Step 1.5 — Topic Refinement (Socratic interview)

Invoke the `topic-refine` skill **in the main session** (not a subagent — the interview needs TUI interactivity). Pass `$ARGUMENTS` as `raw_input`.

```bash
# The skill is self-contained; Claude reads its SKILL.md and runs the interview.
# No CLI invocation here — the main session calls the skill directly.
```

The skill will:

1. Run 2–5 adaptive rounds asking from 3 perspectives (Scope Definer / Keyword Strategist / Triage Sharpener).
2. Write `research/topics/.pending.topic.json` on termination.
3. Validate it with `topic_spec.py validate`.

After the skill returns, confirm the staging file exists:

```bash
test -f /home/irteam/sw/research_hub/research/topics/.pending.topic.json \
    || { echo "topic-refine did not emit .pending.topic.json"; exit 3; }
python3 /home/irteam/sw/research_hub/.claude/skills/topic-refine/scripts/topic_spec.py \
    validate /home/irteam/sw/research_hub/research/topics/.pending.topic.json
```

**Skip conditions**:

- User passes `--slug <existing>` AND `research/topics/<existing>.topic.json` already exists → skip refinement, use the existing spec.
- User types a valid trigger phrase (`proceed` / `진행해줘` etc.) **immediately** on the first prompt — treat as interview skip, but still emit a minimal `.pending.topic.json` (clarity_scores all 0, termination_reason `user_early_exit`) from the raw input.

## Step 2 — Enter the stage (allocate v<N>)
```

- [ ] **Step 2: Append topic.json rename to Step 2**

In `.claude/commands/research-papers.md`, find the existing Step 2 block (lines 18–30 before edit; line numbers shift after Step 1.5 insertion, so locate by content):

```markdown
Parse the returned JSON (`slug`, `stage_version`, `plan_dir`, `report_dir`). If `status: "busy"`, the previous stage did not complete — ask the user whether to (a) `stage-complete --force` the previous one, or (b) abort. Do not pick silently.
```

Replace with:

```markdown
Parse the returned JSON (`slug`, `stage_version`, `plan_dir`, `report_dir`). If `status: "busy"`, the previous stage did not complete — ask the user whether to (a) `stage-complete --force` the previous one, or (b) abort. Do not pick silently.

After slug allocation, rename the staging topic spec:

```bash
mv /home/irteam/sw/research_hub/research/topics/.pending.topic.json \
   /home/irteam/sw/research_hub/research/topics/<slug>.topic.json
```

If the rename fails (file missing — only possible when using `--slug <existing>` with a pre-existing spec), proceed using the existing `<slug>.topic.json`.
```

- [ ] **Step 3: Update Step 3 to pass topic.json path**

In `.claude/commands/research-papers.md`, find the Step 3 dispatch list:

```markdown
Dispatch the `orchestrator` agent with:

- stage: `papers`
- slug: (from script output)
- stage_version: (from script output)
- plan_dir: (from script output)
- topic: $ARGUMENTS
```

Replace with:

```markdown
Dispatch the `orchestrator` agent with:

- stage: `papers`
- slug: (from script output)
- stage_version: (from script output)
- plan_dir: (from script output)
- topic_spec: `research/topics/<slug>.topic.json` (canonical — consumed by paper-hunter A-1 and paper-triage A-2)
- topic (legacy fallback): $ARGUMENTS (raw user string, used only if orchestrator cannot find the spec)
```

- [ ] **Step 4: Verify the edits**

```bash
grep -n "Step 1.5\|topic_spec\|.pending.topic.json" /home/irteam/sw/research_hub/.claude/commands/research-papers.md
```

Expected: at least 5 matches across the three edits.

- [ ] **Step 5: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/commands/research-papers.md
git commit -m "feat(research-papers): insert Step 1.5 topic refinement before stage-enter

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 6: Update `orchestrator` agent — pass topic.json to Phase A / C

**Files:**
- Modify: `.claude/agents/orchestrator.md` (papers stage Phase A dispatch section + Phase C A-2 triage dispatch section + Report payload section)

- [ ] **Step 1: Read orchestrator.md to locate the papers stage blocks**

```bash
grep -n "paper-hunter\|paper-triage\|papers stage\|Phase A\|A-2" /home/irteam/sw/research_hub/.claude/agents/orchestrator.md
```

Record line numbers for: (a) where paper-hunter is dispatched in Phase A, (b) where paper-triage is dispatched in Phase C A-2, (c) where the Report payload is built for papers stage.

- [ ] **Step 2: Edit Phase A paper-hunter dispatch — add topic_spec input**

Find the block where orchestrator dispatches `paper-hunter` for Phase A PLAN.md writing. Insert this paragraph immediately before the dispatch bullet list:

```markdown
**topic.json ingestion**: before dispatching paper-hunter, read `research/topics/<slug>.topic.json` (canonical input from `/research-papers` Step 1.5). Extract `refined_topic`, `keyword_groups`, `scope.{venues,years,include_arxiv}` and include them verbatim in the paper-hunter prompt. If the file is missing (legacy call path), fall back to the raw `topic` string.
```

- [ ] **Step 3: Edit Phase C A-2 paper-triage dispatch — use `--topic-spec`**

Find the block where orchestrator dispatches `paper-triage` for Phase C sub-phase A-2. Replace whatever `--topic "..."` invocation example exists with:

```markdown
```bash
python3 .claude/skills/paper-triage/scripts/collect_abstracts.py \
    --glob "papers/metadata/**/*.raw.md" > /tmp/triage_input.json

# paper-triage agent prompt: pass --topic-spec path
# (legacy --topic mode remains for direct user invocations)
paper-triage --topic-spec research/topics/<slug>.topic.json --threshold 3.0
```
```

If no such concrete example exists, append one as a new paragraph under the A-2 dispatch description.

- [ ] **Step 4: Edit Report payload build — surface topic.json fields**

Find the block where orchestrator constructs the payload JSON for `report_builder.py` in papers stage completion. Add to the `body` object:

```markdown
The papers-stage `body` payload MUST include these fields (from `<slug>.topic.json`):

- `refined_topic`: string from topic.json
- `clarity_scores`: object `{scope, triage, keywords}` from topic.json
- `interview_rounds`: int from topic.json
- `termination_reason`: string from topic.json
```

- [ ] **Step 5: Verify the edits**

```bash
grep -n "topic_spec\|topic-spec\|refined_topic\|clarity_scores" /home/irteam/sw/research_hub/.claude/agents/orchestrator.md
```

Expected: at least 4 matches across the three insertions.

- [ ] **Step 6: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/agents/orchestrator.md
git commit -m "feat(orchestrator): consume topic.json in papers Phase A/C + Report payload

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 7: Extend `report_builder.py` papers body — surface refined_topic + clarity_scores

**Files:**
- Modify: `.claude/scripts/report_builder.py` (docstring payload schema + `_body_papers_md` function)
- Modify: `.claude/tests/test_topic_spec.py` (already has one papers-report test we add here)

- [ ] **Step 1: Add failing test for papers body with topic.json fields**

Append to `.claude/tests/test_topic_spec.py` (ABOVE the `def main()` function):

```python
def test_report_builder_papers_body_includes_topic_json_fields() -> None:
    """report_builder.py papers body renders refined_topic + clarity_scores."""
    import importlib.util
    rb_path = HERE.parent / "scripts" / "report_builder.py"
    spec = importlib.util.spec_from_file_location("report_builder", rb_path)
    rb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rb)

    body = {
        "refined_topic": "Diffusion LM 분석 논문 수집",
        "clarity_scores": {"scope": 0.85, "triage": 0.80, "keywords": 0.75},
        "interview_rounds": 3,
        "termination_reason": "floor",
        "collection_stats": {},
        "triage": {},
        "summarized": [],
        "rag_delta": {},
        "kg_delta": {},
    }
    out = rb._body_papers_md(body)
    assert "Diffusion LM 분석 논문 수집" in out, "refined_topic not rendered"
    assert "0.85" in out and "0.80" in out and "0.75" in out, "clarity_scores not rendered"
    assert "floor" in out, "termination_reason not rendered"
    assert "3" in out, "interview_rounds not rendered"
```

Also add this test to the `tests` list inside `main()`:

```python
        test_report_builder_papers_body_includes_topic_json_fields,
```

- [ ] **Step 2: Run to verify it fails**

```bash
cd /home/irteam/sw/research_hub
python3 .claude/tests/test_topic_spec.py
```

Expected: `test_report_builder_papers_body_includes_topic_json_fields` fails with "refined_topic not rendered" (the field is not yet in `_body_papers_md`).

- [ ] **Step 3: Update the docstring payload schema**

In `.claude/scripts/report_builder.py`, find the `papers:` block inside the module docstring (around line 41–48):

```python
papers:
  collection_stats: {"venue_year_matrix": [...], "totals": {...}}
  triage: {"histogram": "<ascii>", "accepted": [...], "rejected": [...], "threshold": 3.0}
  summarized: [{"slug": "...", "venue": "...", "year": "...", "title": "...", "completeness": "..."}]
  rag_delta: {"chunks_added": N, "total_files": N, "total_chunks": N, "embed_model": "..."}
  kg_delta: {"nodes_added": N, "by_type": {...}}
  anomalies: ["..."]
```

Replace with:

```python
papers:
  refined_topic: "<str — from research/topics/<slug>.topic.json>"
  clarity_scores: {"scope": float, "triage": float, "keywords": float}
  interview_rounds: int
  termination_reason: "floor|plateau|ceiling|user_early_exit"
  collection_stats: {"venue_year_matrix": [...], "totals": {...}}
  triage: {"histogram": "<ascii>", "accepted": [...], "rejected": [...], "threshold": 3.0}
  summarized: [{"slug": "...", "venue": "...", "year": "...", "title": "...", "completeness": "..."}]
  rag_delta: {"chunks_added": N, "total_files": N, "total_chunks": N, "embed_model": "..."}
  kg_delta: {"nodes_added": N, "by_type": {...}}
  anomalies: ["..."]
```

- [ ] **Step 4: Prepend a new "Topic Refinement" section to `_body_papers_md`**

In `.claude/scripts/report_builder.py`, find the `_body_papers_md` function (around line 199). Immediately after the `out: list[str] = []` line, insert this block (BEFORE the existing `## Collection Statistics` block):

```python
    # Topic Refinement (from research/topics/<slug>.topic.json)
    out.append("## Topic Refinement\n")
    refined = body.get("refined_topic")
    cs = body.get("clarity_scores") or {}
    if refined:
        out.append(f"- **Refined topic**: {refined}")
    out.append(
        f"- **Clarity scores**: scope={cs.get('scope','?')} "
        f"triage={cs.get('triage','?')} keywords={cs.get('keywords','?')}"
    )
    out.append(f"- **Interview rounds**: {body.get('interview_rounds','?')}")
    out.append(f"- **Termination**: {body.get('termination_reason','?')}")
    out.append("")
```

- [ ] **Step 5: Run tests to verify they pass**

```bash
cd /home/irteam/sw/research_hub
python3 .claude/tests/test_topic_spec.py
```

Expected: `8 passed`.

- [ ] **Step 6: Commit**

```bash
cd /home/irteam/sw/research_hub
git add .claude/scripts/report_builder.py .claude/tests/test_topic_spec.py
git commit -m "feat(report-builder): render topic.json fields in papers stage Report

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 8: Update `CLAUDE.md` — document Step 1.5 in §4.1 and §4.2

**Files:**
- Modify: `/home1/irteam/sw/research_hub/CLAUDE.md` (§4.1 papers row in Stage × Phase table + §4.2 Phase A 프로토콜 공통 block)

- [ ] **Step 1: Update §4.1 papers row**

In `/home1/irteam/sw/research_hub/CLAUDE.md`, find the §4.1 table row for `papers`:

```markdown
| `papers` | `/research-papers <topic>` | paper-hunter가 `research/plans/papers/<slug>/v<N>/PLAN.md` 작성 | A-1 paper-hunter → A-2 paper-triage → A-3 paper-summarizer → A-4 rag-curator | `papers/marp-summary/<V>/<Y>/*.md` + `research/reports/papers/<slug>/v<N>/{Report.md, Report.slides.md}` |
```

Replace with:

```markdown
| `papers` | `/research-papers <topic>` | **Step 1.5 topic-refine (Socratic interview, main session)** → paper-hunter가 `research/plans/papers/<slug>/v<N>/PLAN.md` 작성 (topic.json 기반) | A-1 paper-hunter → A-2 paper-triage (`--topic-spec`) → A-3 paper-summarizer → A-4 rag-curator | `research/topics/<slug>.topic.json` + `papers/marp-summary/<V>/<Y>/*.md` + `research/reports/papers/<slug>/v<N>/{Report.md, Report.slides.md}` |
```

- [ ] **Step 2: Add one-liner to §4.2 Phase A 프로토콜**

In `/home1/irteam/sw/research_hub/CLAUDE.md`, find the §4.2 bullet that starts with `- **Phase A**:`:

```markdown
- **Phase A**: 담당 에이전트가 PLAN.md만 작성. 부작용(논문 다운로드·답변 작성·코드 생성·실험 실행) 금지. 선행 산출물 부재 시 `⚠ Prerequisite Missing` 블록 삽입 (차단 아님, 경고만).
```

Replace with:

```markdown
- **Phase A**: 담당 에이전트가 PLAN.md만 작성. 부작용(논문 다운로드·답변 작성·코드 생성·실험 실행) 금지. 선행 산출물 부재 시 `⚠ Prerequisite Missing` 블록 삽입 (차단 아님, 경고만). **papers stage는 Phase A 앞에 Step 1.5 topic-refine interview가 실행되어 `research/topics/<slug>.topic.json`을 생성하며, PLAN.md는 이 스펙을 canonical 입력으로 쓴다.**
```

- [ ] **Step 3: Verify the edits**

```bash
grep -n "topic-refine\|topic.json\|topic-spec" /home1/irteam/sw/research_hub/CLAUDE.md
```

Expected: at least 3 matches (§4.1 table, §4.2 Phase A bullet, §4.1 artifacts column).

- [ ] **Step 4: Commit**

```bash
cd /home/irteam/sw/research_hub
git add CLAUDE.md
git commit -m "docs(CLAUDE): document Step 1.5 topic-refine in §4.1 / §4.2

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

### Task 9: End-to-end smoke test (manual dry run)

**Files:**
- No file changes. This task verifies the wiring by running the pieces in isolation.

- [ ] **Step 1: Generate a template and validate it**

```bash
cd /home/irteam/sw/research_hub
python3 .claude/skills/topic-refine/scripts/topic_spec.py template \
    --raw-input "Diffusion LLM 분석 논문" > /tmp/smoke.topic.json
python3 .claude/skills/topic-refine/scripts/topic_spec.py validate /tmp/smoke.topic.json
```

Expected output of `validate`: `ok` with exit 0.

(Note: the template has empty arrays for some required fields, but they exist as keys, so structural validation passes. Range checks for clarity_scores fire only if values fall outside 0.0–1.0, and 0.0 is valid.)

- [ ] **Step 2: Fill in a realistic payload and validate**

```bash
cd /home/irteam/sw/research_hub
cat > /tmp/smoke.topic.json <<'EOF'
{
  "version": 1,
  "created": "2026-04-16T20:00:00+09:00",
  "raw_input": "Diffusion LLM 분석 논문",
  "refined_topic": "Diffusion LM training/sampling analysis",
  "triage_context": {
    "core_question": "Diffusion LM 분석 논문인가?",
    "include": ["Discrete/masked diffusion to text"],
    "exclude": ["Image/audio diffusion"],
    "signal_methods": ["MDLM", "LLaDA"]
  },
  "keyword_groups": [["diffusion language model", "diffusion LLM"], ["discrete diffusion", "masked diffusion"]],
  "scope": {"venues": ["ICLR", "NeurIPS"], "years": [2026, 2025], "include_arxiv": false},
  "clarity_scores": {"scope": 0.85, "triage": 0.80, "keywords": 0.75},
  "termination_reason": "floor",
  "interview_rounds": 3,
  "interview_log": []
}
EOF
python3 .claude/skills/topic-refine/scripts/topic_spec.py validate /tmp/smoke.topic.json
python3 .claude/skills/topic-refine/scripts/topic_spec.py get /tmp/smoke.topic.json \
    triage_context.core_question
```

Expected: `ok`, then `Diffusion LM 분석 논문인가?`.

- [ ] **Step 3: Test validator rejects a broken payload**

```bash
cd /home/irteam/sw/research_hub
cat > /tmp/smoke_bad.topic.json <<'EOF'
{"version": 1, "raw_input": "x"}
EOF
python3 .claude/skills/topic-refine/scripts/topic_spec.py validate /tmp/smoke_bad.topic.json
echo "exit=$?"
```

Expected: multiple "missing top-level field:" lines on stderr, `exit=2`.

- [ ] **Step 4: Confirm report_builder.py renders with topic.json fields**

```bash
cd /home/irteam/sw/research_hub
cat > /tmp/rb_payload.json <<'EOF'
{
  "stage": "papers",
  "slug": "smoke-test",
  "stage_version": 1,
  "started_at": "2026-04-16T20:00:00+09:00",
  "completed_at": "2026-04-16T21:00:00+09:00",
  "plan_path": "research/plans/papers/smoke-test/v1/PLAN.md",
  "sub_phase_trace": ["A-1", "A-2", "A-3", "A-4"],
  "status": "success",
  "executive_summary": "Smoke test run.",
  "success_criteria": [],
  "artifacts": [],
  "deviations": "",
  "known_gaps": "",
  "outcome_summary": "ok",
  "body": {
    "refined_topic": "Diffusion LM analysis",
    "clarity_scores": {"scope": 0.85, "triage": 0.80, "keywords": 0.75},
    "interview_rounds": 3,
    "termination_reason": "floor",
    "collection_stats": {"totals": {"whitelist": 0}},
    "triage": {"threshold": 3.0, "accepted": [], "rejected": []},
    "summarized": [],
    "rag_delta": {"chunks_added": 0, "total_files": 0, "total_chunks": 0, "embed_model": "bge-m3"},
    "kg_delta": {"nodes_added": 0}
  }
}
EOF
python3 .claude/scripts/report_builder.py --payload /tmp/rb_payload.json \
    --root /home/irteam/sw/research_hub --dry-run 2>&1 | head -30
```

(If `--dry-run` isn't supported by `report_builder.py`, inspect the file manually instead — the goal is to see the `## Topic Refinement` block render.)

Expected: output includes `## Topic Refinement` with `Diffusion LM analysis`, `scope=0.85 triage=0.80 keywords=0.75`, and `floor`.

- [ ] **Step 5: Final test-suite run**

```bash
cd /home/irteam/sw/research_hub
python3 .claude/tests/test_loop_state.py && python3 .claude/tests/test_topic_spec.py
```

Expected: both test scripts report all tests passing, no regressions.

- [ ] **Step 6: No commit needed (this task is read-only verification)**

If smoke tests reveal a bug, add a follow-up task before marking the plan complete.

---

## Self-Review Checklist

**Spec coverage:**

| Spec Section | Task |
|---|---|
| §1 Architecture — Step 1.5 insertion | Task 5 |
| §2 Interview protocol — 3 perspectives, round flow | Task 2 |
| §2.3 Termination rules (floor/plateau/ceiling/early-exit) | Task 2 (skill), Task 1 (schema enforces `termination_reason` enum) |
| §3 Clarity scoring (no weighted aggregate) | Task 2 (skill documents rubric), Task 1 (validator checks 0.0–1.0 range) |
| §4.1 topic.json schema | Task 1 (validator + template) |
| §4.2 Consumer contract — paper-hunter | Task 6 (orchestrator passes fields) |
| §4.2 Consumer contract — paper-triage | Task 3 (skill), Task 4 (agent) |
| §4.2 Consumer contract — orchestrator | Task 6 |
| §5.1 New files — topic-refine SKILL.md | Task 2 |
| §5.1 topic-refiner.md NOT created | (intentional no-op, no task) |
| §5.2 Changed files — research-papers.md | Task 5 |
| §5.2 Changed files — paper-triage.md | Task 4 |
| §5.2 Changed files — paper-triage SKILL.md | Task 3 |
| §5.2 Changed files — orchestrator.md | Task 6 |
| §5.2 Changed files — CLAUDE.md | Task 8 |
| §5.2 Changed files — report_builder.py | Task 7 |
| §5.3 Unchanged files (hunt SKILL, collect_abstracts, loop_state) | (nothing to do) |

All spec sections covered.

**Placeholder scan:** No TBD/TODO in plan. Every code step has concrete content.

**Type consistency:**

- `topic.json` field names match across Task 1 (validator), Task 2 (skill schema block), Task 6 (orchestrator body), Task 7 (report_builder), Task 8 (CLAUDE.md): `refined_topic`, `clarity_scores.{scope,triage,keywords}`, `triage_context.{core_question,include,exclude,signal_methods}`, `termination_reason`, `interview_rounds`. ✓
- CLI flag name `--topic-spec` (not `--topic_spec` or `--topic-path`) consistent across Task 3, Task 4, Task 6. ✓
- Validator exit codes: `0` ok, `2` invalid, `3` missing field on `get`. Consistent between Task 1 code and Task 9 smoke expectations. ✓
