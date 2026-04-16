# Topic Refiner: Socratic Interview Preprocessor for `/research-papers`

**Date**: 2026-04-16
**Status**: Approved (pending implementation plan)

## Problem

Users invoke `/research-papers` with vague one-line topics (e.g. "Diffusion LLM에서 분석 논문들 찾아줘"). The current flow passes that raw string straight into paper-hunter (Phase A planner) which must guess scope, keyword expansion, and triage focus in one shot. When guesses are wrong, the whole downstream chain (hunt → triage → summarize → RAG) wastes effort on irrelevant papers, and the user only sees the mismatch at the PLAN.md review gate — after Phase A has already committed to an interpretation.

Ouroboros (external reference) addresses the same problem with a Socratic multi-perspective interview that scores clarity on multiple dimensions and terminates when the question is sharp enough. We adapt that pattern to this harness.

## Goal

Insert a **topic-refinement preprocessor** at the very start of `/research-papers` that:

1. Interviews the user with a small, fixed panel of research-oriented perspectives.
2. Runs **adaptive rounds** — continues asking until clarity plateaus, not a fixed count.
3. Emits a structured `topic.json` spec that downstream agents (paper-hunter, paper-triage, orchestrator) consume instead of the raw user string.

Non-goals: refine qa/experiments/analyze topics (only `papers` stage), generate research hypotheses (divergent ideation is forbidden), replace Phase A planning (topic.json feeds Phase A, not replaces it).

## Section 1 — Architecture Overview

```
User: /research-papers "<raw topic>"
  │
  ▼
Step 1: Preflight (existing — empty-topic check)
  │
  ▼
Step 1.5: Topic Refinement (NEW)
  ├─ Claude (main session) runs topic-refine skill
  ├─ Socratic interview: 2–5 adaptive rounds
  ├─ 3 perspectives per round (Scope Definer / Keyword Strategist / Triage Sharpener)
  ├─ Clarity scored 3-dim after each round
  └─ Writes research/topics/<slug>.topic.json
  │
  ▼
Step 2: stage-enter → allocate v<N> (existing)
  │
  ▼
Step 3: Phase A dispatch to orchestrator
  └─ orchestrator reads topic.json, calls paper-hunter for PLAN.md
  │
  ▼
Step 4–6: wait → Phase B+C → Report (existing)
```

**Key design choice**: Step 1.5 runs in the **main session** (not a subagent dispatch). The interview is user-interactive — a subagent cannot pause and ask the user questions. The skill provides the interview script; Claude executes it directly with TUI turns.

**Slug allocation**: `stage-enter` still owns slug allocation (Step 2). Step 1.5 writes `topic.json` to a staging path first (`research/topics/.pending.topic.json`), then renames it to `<slug>.topic.json` after Step 2 returns the slug.

## Section 2 — Interview Protocol

### 2.1 The 3-Perspective Panel

Each round, Claude generates questions from three fixed angles (adapted from Ouroboros's 5-perspective panel, reduced to what's relevant for research-paper collection):

| Perspective | What it probes | Example question |
|---|---|---|
| **Scope Definer** | venue whitelist, year range, arxiv opt-in, expected corpus size | "Whitelist 6개 venue 중 특정 분야(NLP vs ML conferences) 우선이 있나요, 아니면 전부?" |
| **Keyword Strategist** | which 2 keyword axes, 3-variant expansion completeness | "Diffusion LLM 축 외에 second axis가 필요한가요? (예: evaluation / training dynamics / sampling)" |
| **Triage Sharpener** | core research question, include/exclude criteria, signal methods | "Image/audio diffusion 논문은 확실히 제외? text만 원한다면 triage가 그걸 알아야 합니다." |

### 2.2 Round Flow

Each round:
1. Claude picks **1–3 questions** (not all 3 perspectives every round — later rounds ask fewer).
2. Presents them in one message, one question per paragraph, labeled by perspective.
3. User answers in free text.
4. Claude scores clarity on 3 dimensions (§3) and decides continue / terminate.

### 2.3 Termination Rules

The interview terminates when **any** of:

- **Hard ceiling**: 5 rounds (prevents runaway).
- **Clarity floor**: all 3 dimension scores ≥ 0.7.
- **Plateau**: 2 consecutive rounds with delta clarity < 0.05 on every dimension.
- **User escape**: user types `proceed` / `진행` / `done` / `이대로` — forces termination even if clarity is low (records in `interview_log` as `user_early_exit: true`).

Minimum 2 rounds (prevents "skip refinement" shortcut unless user explicitly early-exits).

> Note: these escape phrases overlap lexically with the Phase B→C trigger whitelist (CLAUDE.md §4.3) but are **interview-local** — they only terminate the topic refinement loop. The Phase B gate is a separate later prompt after PLAN.md is written; the user has to re-trigger there.

### 2.4 Divergence Guard

The interview **never proposes new research directions, methods, or hypotheses**. Questions are strictly about narrowing the user's existing intent. If the user's answer invites divergence ("뭐가 재밌을까?"), Claude redirects: "재미있는 주제 추천은 이 flow의 역할이 아닙니다 — 기존에 보고 싶은 방향을 좁히는 단계입니다."

## Section 3 — Clarity Scoring & Termination

### 3.1 Three Dimensions

After each round, Claude self-assesses the current understanding on 3 dimensions, each 0.0–1.0:

| Dimension | What it measures | 1.0 means |
|---|---|---|
| **scope** | venue/year/arxiv-opt-in specificity | "6 whitelist venues, years 2023–2026, include_arxiv=false" is fully specified |
| **triage** | core question + include/exclude + signal methods | triage-agent can reject off-topic papers without guessing |
| **keywords** | 2 axes chosen + 3-variant expansion planned | hunter can run `hunt.py --keywords ...` without further prompting |

**No weighted aggregate score.** Termination is governed purely by the **floor rule** in §2.3 (all 3 dimensions ≥ 0.7) or plateau/ceiling/early-exit. A weighted "ambiguity" number was considered but dropped: since the floor already requires every dimension to clear 0.7 independently, any weighted average would be cosmetic and invite arbitrary tuning. The three raw scores are reported as-is for progress display (§3.2).

### 3.2 Milestone Mapping

For user-facing progress display only (not a termination signal):

| Milestone | Trigger |
|---|---|
| INITIAL | round 1 starting |
| PROGRESS | at least one dimension ≥ 0.5 |
| REFINED | all dimensions ≥ 0.5 |
| READY | termination criteria met (floor, plateau, ceiling, or early-exit) |

Print one-liner between rounds: `[round 2/5] scope=0.6 triage=0.4 keywords=0.7 — PROGRESS`.

### 3.3 Scoring Self-Assessment

Claude scores by inspecting the accumulated `interview_log` and asking itself:

- *scope*: "If I had to run `hunt.py` right now, do I know the venues/years/arxiv flag? Any dimension missing docks 0.3–0.5."
- *triage*: "If I had to write the paper-triage `core_question` + `include` + `exclude` right now, is it sharp enough to reject papers without guessing?"
- *keywords*: "Do I have 2 axes with at least 2–3 variants each, matching the topic's vocabulary?"

No numeric rubric beyond that — Claude judges, then records the score in `interview_log` for auditability.

## Section 4 — Output Format

### 4.1 `topic.json` Schema

Written to `research/topics/<slug>.topic.json`:

```json
{
  "version": 1,
  "created": "2026-04-16T19:30:00+09:00",
  "raw_input": "Diffusion LLM에서 분석 논문들 찾아줘",
  "refined_topic": "Diffusion 기반 언어 모델의 training dynamics / sampling / evaluation 분석 논문을 whitelist 6 venue에서 수집",
  "triage_context": {
    "core_question": "Diffusion 기반 언어 모델(discrete/masked/absorbing)의 동작·학습·샘플링 분석 논문인가?",
    "include": [
      "Discrete / masked / absorbing diffusion을 text generation에 적용",
      "Training dynamics, sampling methods, evaluation에 대한 분석",
      "기존 diffusion LM(MDLM, LLaDA 등)과의 비교"
    ],
    "exclude": [
      "Image / audio / video diffusion (text가 아닌 modality)",
      "순수 autoregressive LM",
      "Diffusion을 도구로만 쓰고 분석 비중이 없는 application paper"
    ],
    "signal_methods": ["MDLM", "LLaDA", "DLLM", "Diffusion-LM", "SEDD", "UDLM"]
  },
  "keyword_groups": [
    ["diffusion language model", "diffusion LLM", "language diffusion model"],
    ["discrete diffusion", "discrete diffusion model", "masked diffusion model"]
  ],
  "scope": {
    "venues": ["NeurIPS", "AAAI", "ICLR", "ICML", "ACL", "EMNLP"],
    "years": [2026, 2025, 2024, 2023],
    "include_arxiv": false
  },
  "clarity_scores": {
    "scope": 0.85,
    "triage": 0.80,
    "keywords": 0.75
  },
  "termination_reason": "floor",
  "interview_rounds": 3,
  "interview_log": [
    {
      "round": 1,
      "perspectives_used": ["Scope Definer", "Triage Sharpener"],
      "questions": "…",
      "user_answer": "…",
      "scores_after": {"scope": 0.5, "triage": 0.3, "keywords": 0.2}
    }
  ]
}
```

### 4.2 Consumer Contract

- **paper-hunter (Phase A)**: reads `keyword_groups` → `--keywords` CLI args; reads `scope.venues/years/include_arxiv` → `--venues-whitelist-all --years --include-arxiv` flags; writes PLAN.md citing `refined_topic`.
- **paper-triage (Phase C A-2)**: reads `triage_context` (not a flat string anymore) → uses `core_question` + `include` + `exclude` + `signal_methods` for 0–5 scoring. Backwards-compatible `--topic "<string>"` mode is retained for manual invocations.
- **orchestrator**: passes `topic.json` path to both agents; includes `refined_topic` + `clarity_scores` in the Report.md generated at stage-complete.

### 4.3 Storage Rules

- **Path**: `research/topics/<slug>.topic.json` (one per slug).
- **Versioning**: if `/research-papers` re-runs with an existing slug and user re-refines, overwrite in place (last interview wins). Old `interview_log` is lost — not a spec'd requirement to preserve it.
- **No embedding**: topic.json is not indexed in RAG (not a paper).

## Section 5 — Integration Points

### 5.1 New Files

| Path | Purpose |
|---|---|
| `.claude/skills/topic-refine/SKILL.md` | Interview protocol: 3 perspectives, round flow, termination rules, scoring rubric, topic.json emit template. Invoked by main session, not a subagent. |
| `.claude/agents/topic-refiner.md` | **NOT CREATED** — topic refinement is skill-only (runs in main session). This row left for explicit no-op documentation. |

Decision: skill-only, no dedicated agent file. The main session invokes the skill directly. This matches the pattern used by `paper-triage` (which has both a skill and an agent, but the skill is the source of truth; agent is just a dispatch wrapper). A dedicated agent wrapper is unnecessary because the interview requires the main session's TUI interactivity.

### 5.2 Changed Files

| File | Change |
|---|---|
| `.claude/commands/research-papers.md` | Insert **Step 1.5 — Topic Refinement** between current Step 1 (Preflight) and Step 2 (stage-enter). New step: invoke `topic-refine` skill, produce `.pending.topic.json`, then after Step 2 rename to `<slug>.topic.json`. Update Step 3 to pass `topic.json` path to orchestrator dispatch. |
| `.claude/agents/paper-triage.md` | Update **입력/출력 프로토콜** section: accept new `--topic-spec <path>` mode alongside existing `--topic "<string>"`. When `--topic-spec` given, read `triage_context.{core_question,include,exclude,signal_methods}` and use them in the scoring rubric. Update description to mention topic.json. |
| `.claude/skills/paper-triage/SKILL.md` | Document the `--topic-spec` mode. Add section: "triage_context 입력 해석 — core_question으로 판단, include/exclude로 경계, signal_methods는 +1 보너스 신호". |
| `.claude/agents/orchestrator.md` | Phase A dispatch instructions: pass `topic.json` path to paper-hunter (Phase A) and paper-triage (Phase C A-2). Phase C completion: include `refined_topic` + `clarity_scores` in Report payload JSON. |
| `CLAUDE.md` (research_hub) | §4.1 Stage × Phase 매핑 table: update `papers` row Phase A description to "topic-refine → paper-hunter PLAN.md (topic.json 기반)". §4.2 Phase A 프로토콜 공통: add one-liner "papers stage는 Phase A 앞에 Step 1.5 topic refinement interview를 실행한다". |
| `.claude/scripts/report_builder.py` | Extend payload schema: papers stage Report includes `refined_topic`, `clarity_scores`, `interview_rounds` from topic.json. |

### 5.3 Unchanged Files (intentional)

- `.claude/skills/paper-hunt/SKILL.md` — hunter already takes `--keywords` CLI args; topic.json consumer is the caller (orchestrator or command), not the skill itself.
- `.claude/agents/paper-hunter.md` — same; it consumes a PLAN.md written by the Phase A planner, which is now informed by topic.json.
- `.claude/skills/paper-triage/scripts/collect_abstracts.py` — pure metadata extraction, no topic handling.
- `loop_state.json` v3 schema — topic refinement completes before `stage-enter`, so the state machine is unchanged.
- All downstream stages (qa/experiments/analyze) — this refactor is scoped to `papers`.

### 5.4 Rollout Order

Dependencies imply:

1. `topic-refine/SKILL.md` + `paper-triage` (SKILL + agent) updated together — the new `triage_context` format is the coupling point.
2. `research-papers.md` command wired to invoke the skill — once downstream consumers accept the new format.
3. `orchestrator.md` + `report_builder.py` + `CLAUDE.md` — doc/report polish, no functional dependency.

Each layer should be implementable and smoke-testable independently (e.g. topic-refine skill can be invoked manually for testing before the command wiring lands).

## Success Criteria

1. `/research-papers "vague topic"` triggers a 2–5 round interview before `stage-enter`.
2. `research/topics/<slug>.topic.json` exists after every successful `/research-papers` run, with all schema fields populated.
3. paper-hunter and paper-triage consume `topic.json` (via command/orchestrator plumbing); manual `--topic "<string>"` mode for triage remains functional for non-command invocations.
4. Interview terminates on clarity plateau or user early-exit — never infinite-loops.
5. Divergence guard: interview does not propose new research directions in any test case.
6. Report.md for papers stage includes `refined_topic` and final `clarity_scores`.
