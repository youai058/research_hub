---
title: "NI Sampling: Accelerating Discrete Diffusion Sampling by Token Order Optimization"
authors: ["Enshu Liu", "Xuefei Ning", "Yu Wang", "Zinan Lin"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "rrD1U0Izt5"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/cbfe47ff9964579c485146f483a99f56ee39c8b4.pdf"
published: "2026"
categories: []
keywords: ["Discrete Diffusion Sampling; Neural Indicator"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:48+09:00"
---

# NI Sampling: Accelerating Discrete Diffusion Sampling by Token Order Optimization

## Abstract
Discrete diffusion language models (dLLMs) have recently emerged as a promising alternative to traditional autoregressive approaches, offering the flexibility to generate tokens in arbitrary orders and the potential of parallel decoding. However, existing heuristic sampling strategies remain inefficient: they choose only a small part of tokens to sample at each step, leaving substantial room for improvement. In this work, we study the problem of token sampling order optimization and demonstrate its significant potential for acceleration. Specifically, we find that fully leveraging correct predictions at each step can reduce the number of sampling iterations by an order of magnitude without compromising accuracy. Based on this, we propose Neural Indicator Sampling (NI Sampling), a general sampling order optimization framework that utilize a neural indicator to decide which tokens should be sampled at each step. We further propose a novel trajectory-preserving objective to train the indicator. Experiments on LLaDA and Dream models across multiple benchmarks show that our method achieves up to 14.3$\times$ acceleration over full-step sampling with negligible performance drop, and consistently outperforms confidence threshold sampling in the accuracy–step trade-off.

## Metadata
- venue: ICLR
- year: 2026
- authors: Enshu Liu, Xuefei Ning, Yu Wang, Zinan Lin
- arxiv_id: 
- openreview_id: rrD1U0Izt5
- anthology_id: 
- pdf_url: https://openreview.net/pdf/cbfe47ff9964579c485146f483a99f56ee39c8b4.pdf
- published: 2026
- keywords: Discrete Diffusion Sampling; Neural Indicator
