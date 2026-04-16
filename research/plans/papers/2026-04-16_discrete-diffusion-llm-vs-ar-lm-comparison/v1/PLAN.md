# PLAN.md — papers stage

> **Slug**: `2026-04-16_discrete-diffusion-llm-vs-ar-lm-comparison`
> **Stage version**: 1
> **Created**: 2026-04-16
> **Topic spec**: `research/topics/2026-04-16_discrete-diffusion-llm-vs-ar-lm-comparison.topic.json`

---

## Goal

Discrete diffusion 기반 텍스트 생성 모델(masked diffusion 포함)과 autoregressive LM의 성능/특성 비교, 분석, 방법론 개선에 관한 논문을 6개 whitelist venue에서 체계적으로 수집하고, full-text PDF 기반 adaptive Marp 요약을 생성한 뒤 RAG 벡터 스토어에 인덱싱한다.

---

## Inputs

### Topic Specification (from topic-refine interview)

- **Core question**: Discrete diffusion 기반 텍스트 생성 모델(masked diffusion 포함)이 autoregressive LM 대비 어떤 성능/특성 차이를 보이며, 이를 개선하는 방법론은 무엇인가?
- **Include**: discrete diffusion for text generation, masked diffusion language models, AR vs diffusion LM comparison/analysis, new architectures/training methods for diffusion LLMs
- **Exclude**: image/video diffusion (Stable Diffusion, DALL-E, Sora), continuous diffusion for text (continuous latent space, e.g. Diffusion-LM with Gaussian noise), non-generation tasks using diffusion (text classification, embedding)
- **Signal methods**: MDLM, SEDD, D3PM, Plaid

### Keyword Groups

| Group | Keywords |
|-------|----------|
| 1 | `diffusion language model`, `diffusion large language model`, `masked diffusion`, `discrete diffusion`, `large language diffusion model` |

Single-axis keyword strategy. Recall-first: hunter uses broad canonical terms; triage uses topic spec for precision filtering.

---

## Execution Order (Phase C sub-phases)

### A-1: paper-hunter

Scan 6 whitelist venues via OpenReview and ACL Anthology APIs. **No arXiv keyword search** (`include_arxiv: false`).

**Parameters**:

| Parameter | Value |
|-----------|-------|
| `venues` | NeurIPS, AAAI, ICLR, ICML, ACL, EMNLP |
| `years` | 2024, 2025, 2026 |
| `keyword_groups` | `[["diffusion language model", "diffusion large language model", "masked diffusion", "discrete diffusion"]]` |
| `max_per_venue` | 00 |
| `include_arxiv` | `false` |
| `match_scope` | title + abstract (both fields, per lessons-paper.md) |

**Sources**:
- **OpenReview**: ICLR 2024/2025/2026, NeurIPS 2024/2025, ICML 2024/2025/2026, AAAI 2024/2025/2026 -- venue ID based full dump, keyword filter on title+abstract client-side.
- **ACL Anthology**: ACL 2024/2025, EMNLP 2024/2025 -- listing with detail fetch, keyword match on title+abstract.
- **arXiv**: SKIPPED (user did not pass `--include-arxiv`).

**Output**: `papers/metadata/<Venue>/<Year>/<slug>.raw.md` files. Near-duplicates (title cosine > 0.95) are deduped; venue classification ambiguity cases get optional PDF first-page fetch.

### A-2: paper-triage

Score every collected `raw.md` against the topic spec using Claude-native abstract relevance scoring (0-5).

**Parameters**:

| Parameter | Value |
|-----------|-------|
| `triage_threshold` | 3 |
| `topic_spec_path` | `research/topics/2026-04-16_discrete-diffusion-llm-vs-ar-lm-comparison.topic.json` |

**Triage context** (passed from topic spec):
- **core_question**: Discrete diffusion 기반 텍스트 생성 모델(masked diffusion 포함)이 autoregressive LM 대비 어떤 성능/특성 차이를 보이며, 이를 개선하는 방법론은 무엇인가?
- **include**: discrete diffusion for text generation, masked diffusion language models, AR vs diffusion LM comparison/analysis, new architectures/training methods for diffusion LLMs
- **exclude**: image/video diffusion, continuous diffusion for text, non-generation tasks using diffusion
- **signal_methods**: MDLM, SEDD, D3PM, Plaid

**Output**: Accepted paper list (score >= 3). Papers scoring < 3 are logged but excluded from summarization.

### A-3: paper-summarizer

Generate adaptive Marp summaries for all accepted papers using the Gemini digest 2-stage pipeline.

**Pipeline**:
1. **Stage 1 (Gemini)**: `gemini_digest.py` generates dense Markdown digest from full-text PDF -> `papers/digest/<V>/<Y>/<slug>.digest.md` (PROMPT_VERSION v6, multi-figure candidates)
2. **Stage 2 (Claude)**: paper-summarizer reads digest + raw.md metadata -> `papers/marp-summary/<V>/<Y>/<slug>.md` with PLANNING-first workflow (4 anchors: TL;DR, Method, Result, Critical Reading)

**Time estimate**: ~30-60s per paper (Claude reads digest, not raw PDF). Batch size depends on accepted count.

**Output**: `papers/marp-summary/<V>/<Y>/<slug>.md` + sibling `.kg.json` files.

### A-4: rag-curator

Incremental ChromaDB upsert of all new/changed marp-summary files.

**Parameters**:

| Parameter | Value |
|-----------|-------|
| `rag_reindex` | `true` (fresh corpus -- no prior index for this slug) |
| `embedding_model` | BAAI/bge-m3 |
| `chunk_size` | ~1200 tokens |
| `chunking_strategy` | section-based + math/table block preservation |
| `db_path` | `papers/vector_db/chroma` |

**Output**: Updated ChromaDB collection, `manifest.json` with file path -> SHA256 mapping.

---

## Expected Artifacts

| Artifact | Path Pattern | Estimated Count |
|----------|-------------|-----------------|
| Raw metadata | `papers/metadata/<V>/<Y>/<slug>.raw.md` | 제한 없음 (키워드 매칭 전부) |
| Gemini digests | `papers/digest/<V>/<Y>/<slug>.digest.md` | triage 통과분 전부 |
| Marp summaries | `papers/marp-summary/<V>/<Y>/<slug>.md` | triage 통과분 전부 |
| KG byproducts | `papers/marp-summary/<V>/<Y>/<slug>.kg.json` | triage 통과분 전부 |
| ChromaDB | `papers/vector_db/chroma/` | 1 collection |
| RAG manifest | `papers/vector_db/manifest.json` | 1 file |
| Report pair | `research/reports/papers/.../v1/{Report.md, Report.slides.md}` | 2 files |

**수집 수량**: 제한 없음. 키워드 매칭되는 모든 논문을 수집하고, triage(≥3/5)를 통과한 전부를 요약한다.

---

## Resource Bounds

- **API calls**: OpenReview (free), ACL Anthology (free scrape), Gemini (gemini-3-pro-preview, project quota)
- **GPU**: None required for collection/summarization
- **Disk**: ~50MB estimated (PDFs in digest cache + summaries + vector DB)
- **Time**: A-1 ~10-20min, A-2 ~5-10min, A-3 ~15-40min (dependent on accepted count), A-4 ~5min

---

## Success Criteria

1. **A-1 completeness**: At least 20 raw.md files collected across >= 4 venues
2. **A-2 discrimination**: Triage produces a clear accepted/rejected split; accepted papers match topic spec include criteria
3. **A-3 quality**: Every accepted paper has a Marp summary with all 4 anchors (TL;DR, Method, Result, Critical Reading) and a valid PLANNING block
4. **A-4 indexing**: ChromaDB collection contains chunks from all accepted summaries; `manifest.json` SHA256 entries match file count
5. **Report pair**: `Report.md` + `Report.slides.md` generated in `research/reports/papers/2026-04-16_discrete-diffusion-llm-vs-ar-lm-comparison/v1/`

---

## Risks & Alternatives

| Risk | Mitigation |
|------|-----------|
| OpenReview API rate limit or venue ID mismatch | Retry with backoff; fall back to known venue ID patterns per year |
| Too few papers collected (< 10) | Relax keyword matching to partial substring; consider requesting user to enable `--include-arxiv` |
| Gemini digest OOM on large PDFs | `gemini_digest.py` has pymupdf fallback path (SKILL.md §60-67) |
| Triage threshold too aggressive (few accepted) | Review distribution of scores; consider lowering threshold to 2 if > 70% rejected |
| ACL 2025 / EMNLP 2025 not yet on Anthology | Graceful skip with warning in report |

---

## Prerequisite Missing

> **papers/vector_db/chroma/**: ChromaDB directory is empty (only `kg.stale` flag present). A-4 will perform a fresh full index build rather than incremental upsert. This is expected for a first-run scenario and does not block execution.
