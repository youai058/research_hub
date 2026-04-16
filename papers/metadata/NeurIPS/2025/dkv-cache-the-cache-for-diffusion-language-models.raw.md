---
title: "dKV-Cache: The Cache for Diffusion Language Models"
authors: ["Xinyin Ma", "Runpeng Yu", "Gongfan Fang", "Xinchao Wang"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Gppo2JImHs"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/a867ec3b42ee935d1312c7d4231f276f7382aea8.pdf"
published: "2025"
categories: []
keywords: ["Diffusion Language Model", "Inference Efficiency", "KV-Cache"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:20+09:00"
---

# dKV-Cache: The Cache for Diffusion Language Models

## Abstract
Diffusion Language Models (DLMs) have been seen as a promising competitor for autoregressive language models (ARs). However, diffusion language models have long been constrained by slow inference. A core challenge is that their non‑autoregressive architecture and bidirectional attention preclude the key–value cache that accelerates decoding. We address this bottleneck by proposing a KV-cache-like mechanism, **d**elayed **KV-Cache**, for the denoising process of DLMs. Our approach is motivated by the observation that different tokens have distinct representation dynamics throughout the diffusion process. Accordingly, we propose a delayed and conditioned caching strategy for key and value states. We design two complementary variants to cache key and value step‑by‑step: (1) dKV-Cache-Decode, which provides almost lossless acceleration, and even improves performance on long sequences, suggesting that existing DLMs may under‑utilise contextual information during inference. (2) dKV-Cache‑Greedy, which has aggressive caching with reduced lifespan, achieving higher speed-ups with quadratic time complexity at the cost of some performance degradation. dKV-Cache, in final, achieves from 2-10$\times$ speedup in inference, largely narrowing the gap between ARs and DLMs.  We evaluate our dKV-Cache on several benchmarks, delivering acceleration across general language understanding, mathematical, and code‑generation benchmarks. Experiments demonstrate that cache can also be used in DLMs, even in a training-free manner from current DLMs.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Xinyin Ma, Runpeng Yu, Gongfan Fang, Xinchao Wang
- arxiv_id: 
- openreview_id: Gppo2JImHs
- anthology_id: 
- pdf_url: https://openreview.net/pdf/a867ec3b42ee935d1312c7d4231f276f7382aea8.pdf
- published: 2025
- keywords: Diffusion Language Model, Inference Efficiency, KV-Cache
