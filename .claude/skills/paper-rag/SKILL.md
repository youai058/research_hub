---
name: paper-rag
description: "논문 RAG (ChromaDB + bge-m3). 섹션 단위 chunking + 수식/표 보존, SHA256 증분 upsert, query.py, manifest. rag-curator·answer-formulator·planner 사용. 트리거: 'RAG 인덱싱', '벡터 쿼리', '논문 검색', 'chroma 업데이트'."
---

# Paper RAG Skill

ChromaDB + bge-m3 벡터 RAG 파이프라인. 스크립트는 `scripts/`에 번들링되어 있고, rag-curator가 호출한다.

## 스택

- **Embedding**: `BAAI/bge-m3` via `sentence-transformers`
- **Store**: `chromadb.PersistentClient(path="papers/vector_db/chroma")`, collection=`"papers"`
- **Chunker**: 섹션 단위(`##` 헤딩), 수식 블록(`$$...$$`)과 테이블 보존, chunk_size ≤1200 tokens
- **해시**: `hashlib.sha256(file_bytes)` → manifest에 저장

## 파일 구조

```
.claude/skills/paper-rag/
├── SKILL.md
└── scripts/
    ├── index.py    전체/증분 인덱싱
    ├── query.py    top-k 쿼리 CLI
    └── status.py   manifest·collection 상태 보고
```

## 증분 인덱싱 알고리즘 (topic-scoped, manifest v2)

```
1. papers/marp-summary/<topic-slug>/*.md 리스트 수집 (모든 topic 디렉토리)
2. 각 파일의 SHA256 계산 → content_sha
3. manifest.json (v2) 의 files[content_sha] 와 비교
   - new content_sha: chunk + embed + upsert (ID: slug_section_chunk)
   - 같은 content_sha 가 새 topic 디렉토리에 등장: chunks 재embed 없이
     metadata 의 topics_csv / topic__<slug> 만 갱신 (re-upsert metadata only)
   - changed (같은 paper_slug, 다른 content_sha): 기존 chunk ID 들을 delete → 새로 embed + upsert
   - removed: collection 에서 delete + manifest 에서 파일 prune
4. manifest.json 갱신 (files key = content_sha, all_paths/topics 합산)
5. chunks.jsonl 에 로그 추가 (append-only)
```

핵심: 한 paper 가 여러 topic-slug 디렉토리에 동일 content 로 복제되어도 **embedding 은 한 번만** 계산되고 chunk metadata 의 `topics_csv` + `topic__<slug>: True` 플래그로 멀티-topic 멤버십을 표현한다.

## 쿼리 인터페이스

CLI:
```bash
python3 .claude/skills/paper-rag/scripts/query.py "your question" --k 5
python3 .claude/skills/paper-rag/scripts/query.py "your question" --k 5 --topic 2026-05-11_cross-lingual-ai
```

`--topic <slug>` 가 주어지면 내부적으로 `where={f"topic__{slug}": True}` 필터가 ChromaDB query 에 전달된다 — 해당 topic 멤버십이 있는 chunk 만 후보가 된다. topic 미지정 시 전체 collection 대상 검색.

출력 (stdout JSON):
```json
[
  {
    "id": "attack-lldm_3_1",
    "score": 0.87,
    "source": "papers/marp-summary/2026-05-11_cross-lingual-ai/attack-lldm.md",
    "section": "Methodology",
    "text": "...chunk text preview..."
  }
]
```

프로그램 호출 (Python):
```python
import subprocess, json
r = subprocess.run(
    ["python3", ".claude/skills/paper-rag/scripts/query.py", q, "--k", "5"],
    capture_output=True, text=True, check=True,
)
results = json.loads(r.stdout)
```

## 환경 준비

```bash
conda activate LLDM
pip install chromadb sentence-transformers
# bge-m3는 첫 실행 시 HuggingFace에서 자동 다운로드 (~2.3GB)
```

## Chunking 규칙

1. `##` 헤딩으로 섹션 분리
2. 섹션 텍스트가 1200 tokens 초과 시 문단 단위로 재분할
3. `$$...$$` 수식 블록은 **자르지 않음**
4. `|...|` 테이블 블록도 **자르지 않음**
5. chunk metadata (topic-scoped 레이아웃 기준):
   - `paper_slug` (string)
   - `primary_path` (string) — 가장 먼저 인덱스된 topic 디렉토리의 marp-summary 경로
   - `content_sha` (string) — 본문 SHA256 (manifest v2 의 1차 키)
   - `section_title`, `section_idx`, `chunk_idx`
   - `topics_csv` (string) — comma-delimited sorted topic slug 리스트 (예: `"2026-04-19_slotgcg,2026-05-11_cross-lingual-ai"`)
   - `topic__<slug>: True` (bool) — 각 topic 멤버십마다 하나씩. `--topic <slug>` 필터는 ChromaDB `where={f"topic__{slug}": True}` 로 이 키를 본다.
   - 기존 호환 메타: `venue`, `year`, `authors` (있을 때만)

Token 근사: `len(text.split()) * 1.3` (영어 기준). 한국어/수식이 섞이면 `tiktoken`로 정확히.

## manifest.json 구조 (v2, topic-scoped)

```json
{
  "version": 2,
  "embed_model": "BAAI/bge-m3",
  "last_update": "2026-05-12T10:00:00+09:00",
  "files": {
    "<content_sha256>": {
      "paper_slug": "agent-s-an-open-agentic-framework-that-uses-computers-like-a",
      "primary_path": "papers/marp-summary/2026-05-11_cross-lingual-ai/agent-s-....md",
      "all_paths": [
        "papers/marp-summary/2026-05-11_cross-lingual-ai/agent-s-....md",
        "papers/marp-summary/2026-04-19_slotgcg/agent-s-....md"
      ],
      "topics": ["2026-05-11_cross-lingual-ai", "2026-04-19_slotgcg"],
      "chunks_count": 8,
      "indexed_at": "2026-05-12T10:00:00+09:00"
    }
  }
}
```

v1 → v2 차이:
- 1차 키가 **파일 경로**에서 **content_sha256**으로 바뀜 (동일 content 가 여러 topic 에 등장해도 한 entry).
- `all_paths[]` 와 `topics[]` 가 multi-topic 멤버십을 추적.
- `primary_path` 는 첫 인덱싱 당시의 경로 — RAG 결과의 `source` 필드 기본값으로 사용.
- `cursors` 키는 별도 manifest 로 분리됨 (이 파일에서는 제거).

## 실패 모드

- bge-m3 다운로드 실패: HuggingFace mirror 대체 또는 오프라인 캐시 사용
- OOM during embedding: batch_size를 32→8로 줄임
- ChromaDB 손상: `papers/vector_db/chroma/` 백업 후 전체 reindex (`index.py --rebuild`)
- manifest 손상: `index.py --rebuild-manifest`로 해시 재계산

## 쿼리 품질 팁

- 특정 연구 topic 한정 검색은 `--topic <slug>` (예: `--topic 2026-05-11_cross-lingual-ai`)
- 추상적 질문(예: "diffusion과 jailbreak 관계")은 키워드 여러 개로 분해 후 각각 쿼리
- top-k 5~10 권장. 너무 많으면 노이즈.

## 체크리스트

- [ ] `chromadb`, `sentence-transformers`, `pymupdf` 설치 확인
- [ ] `papers/vector_db/chroma/` 디렉토리 존재
- [ ] `manifest.json` 초기화 또는 로드
- [ ] 증분 인덱싱 수행
- [ ] 쿼리 스모크 테스트 (임의 쿼리로 1개 이상 결과 확인)
