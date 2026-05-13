# research_hub `.claude/` Harness

`/home1/irteam/sw/research_hub`에서 운영 중인 **연구용 Claude Code 하네스**의 스냅샷 백업 repo. 본 디렉토리는 사용자 머신의 `.claude/`를 그대로 복제한 것이며, 단독 실행을 가정한 프로젝트가 아니다.

## 구조

```
.claude/
├── agents/      # 14 specialist subagents (paper-hunter, answer-formulator, ...)
├── commands/    # /research-* slash commands (papers, qa, experiments, analyze, ...)
├── hooks/       # SessionStart / UserPromptSubmit / PreToolUse 등 훅 스크립트
├── scripts/     # loop_state.py 등 stage 게이트·loop 상태 관리 유틸
├── skills/      # progressive-disclosure skill 번들 (paper-summarize, experiment-plan 등)
├── tests/       # 하네스 구조·훅·loop_state 회귀 테스트
└── settings.json
```

## 본 repo의 위치

- 본 repo: **스냅샷 백업 전용** (private). 사용자 워크스테이션의 `.claude/`만 담는다.
- 실제 연구 산출물(논문 메타·요약·RAG/KG 인덱스·실험 코드·answer/critique/diagnosis)은 **별도 워크스페이스**에 있으며 본 repo에 포함되지 않는다.
- 마지막 동기화: 부모 repo `7dfb313` 시점의 `.claude/`.

## 제외된 파일

- `.claude/settings.local.json` — 머신별 로컬 설정 (보안·이식성 사유로 제외)
- `__pycache__/`, `*.pyc` — Python 빌드 부산물

## 운영 규칙

- 본 repo는 **하네스 스냅샷**이지 진실의 원천(SSOT)이 아니다. SSOT는 사용자 머신의 `/home1/irteam/sw/research_hub/.claude/`.
- 갱신 방식: 사용자 머신에서 `.claude/`를 임시 디렉토리에 복사 → 단일 커밋 → `git push --force origin main`.
- 따라서 본 repo의 history는 비연속적이며, blame 기반 추적 용도로 쓰지 않는다.

## 관련 문서

부모 프로젝트의 SSOT 문서는 사용자 머신에 있다 (`research_hub/CLAUDE.md`, `research_hub/docs/harness-layout.md`).
