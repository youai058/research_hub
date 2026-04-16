# Topic Refine: Choice Label UX

**Date**: 2026-04-16
**Status**: Approved
**Parent spec**: `2026-04-16-topic-refiner-design.md`

## Problem

topic-refine Socratic interview에서 선택지를 제시할 때 라벨이 없어 사용자가 "두 번째 거"처럼 모호하게 참조해야 함. 또한 모든 질문이 open-ended라 답변 부담이 큼.

## Design

SKILL.md에 **Question Presentation Rules** 섹션을 신설하고, Sample question stems 테이블의 bounded 질문 예시를 `(A)`/`(B)` 포맷으로 업데이트한다.

### 1. Question Presentation Rules (신규 섹션)

질문을 두 mode로 분류:

| Mode | When | Format |
|---|---|---|
| **Bounded choice** | 답이 열거 가능한 유한 집합 (venue 선택, yes/no, 범위 선택, 스타일 선택 등) | `(A)` `(B)` `(C)` ... 라벨 + 한 줄 설명. 마지막에 "또는 자유 텍스트로 답변 가능" 부기 |
| **Open-ended** | 사용자 자유 입력 필요 (키워드 제안, 제외 영역 서술, landmark method 나열 등) | 라벨 없이 질문만. 필요시 `예: ...` 형태로 예시 추가 |

Formatting contract:
- 라벨: 반드시 `(A)`, `(B)`, `(C)`, ... 알파벳 괄호
- 선택지 개수: 2-5개
- 응답 인식: 라벨만("B"), 괄호 포함("(B)"), 자유 텍스트 모두 수용
- 혼합 허용: 한 메시지에 bounded + open-ended 질문 공존 가능

### 2. Sample question stems 업데이트

**Scope Definer** (bounded):
- Before: `"Whitelist 6 venue 전부 대상? NLP vs ML conference 우선이 있나요?"`
- After: `"Venue 범위: (A) whitelist 6개 전체 (B) NLP 우선 (ACL/EMNLP) (C) ML 우선 (ICML/NeurIPS/ICLR) (D) 직접 지정"`
- Before: `"연도 범위는 기본 3년 버킷 [today, -1, -2]? 더 과거까지?"`
- After: `"연도 범위: (A) 최근 3년 (B) 최근 5년 (C) 직접 지정 — 또는 자유 텍스트로 답변 가능"`
- Before: `"arXiv preprint까지 포함할까요 (--include-arxiv)?"`
- After: `"arXiv preprint 포함: (A) 아니오 — whitelist venue만 (B) 예 — arXiv도 포함 (--include-arxiv)"`

**Keyword Strategist** (open-ended 유지):
- 변경 없음. `"첫 번째 축은 <분야명>으로 보임. 두 번째 축 필요? (예: evaluation / training dynamics / sampling)"`

**Triage Sharpener** (혼합):
- Bounded: `"논문 성격: (A) 새 method (B) survey/analysis (C) 둘 다 (D) 직접 지정"`
- Open-ended 유지: `"명확히 제외할 영역?"`, `"Triage가 놓치면 안 되는 landmark method 3-5개는?"`

### 3. Schema / interview_log 변경: 없음

`interview_log.questions`/`user_answer` 필드는 raw text → 선택지 텍스트 포함된 채 자연스럽게 기록됨. 스키마 변경 불필요.

## Scope

- **수정 파일**: `.claude/skills/topic-refine/SKILL.md` (1개)
- **변경 없음**: `topic_spec.py`, `CLAUDE.md`, agent files, `report_builder.py`

## Success Criteria

1. topic-refine 인터뷰에서 bounded 질문은 `(A)`/`(B)` 라벨 포함
2. open-ended 질문은 라벨 없이 유지
3. 사용자가 "B"만 답해도 Claude가 정확히 인식
4. interview_log에 질문+선택지 텍스트가 그대로 기록됨
