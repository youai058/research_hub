---
title: "Breaking AR’s Sampling Bottleneck: Provable Acceleration via Diffusion Language Models"
authors: ["Gen Li", "Changxiao Cai"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "to1VYVar9W"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/1261b5bf2bd40e9c3cabc341d1b097ab4ff4d743.pdf"
published: "2025"
categories: []
keywords: ["diffusion model", "large language model (LLM)", "iteration complexity", "mutual information"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:16+09:00"
---

# Breaking AR’s Sampling Bottleneck: Provable Acceleration via Diffusion Language Models

## Abstract
Diffusion models have emerged as a powerful paradigm for modern generative modeling, demonstrating strong potential for large language models (LLMs). Unlike conventional autoregressive (AR) models that generate tokens sequentially, diffusion models allow for parallel sampling, offering a promising path to accelerate generation and eliminate the left-to-right generation constraints. Despite their empirical success, theoretical understandings of diffusion language models remain underdeveloped. In this work, we develop convergence guarantees for diffusion language models from an information-theoretic perspective. Our analysis demonstrates that the sampling error, measured by the Kullback-Leibler (KL) divergence, decays inversely with the number of iterations $T$ and scales linearly with the mutual information between tokens in the target text sequence. Crucially, our theory covers the regime $T<L$, where $L$ is the text sequence length. This justifies that high-quality samples can be generated with fewer iterations than $L$, thereby breaking the fundamental sampling bottleneck of $L$ steps required by AR models. We further establish matching upper and lower bounds, up to some constant factor, that shows the tightness of our convergence analysis. These results offer novel theoretical insights into the practical effectiveness of diffusion language models.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Gen Li, Changxiao Cai
- arxiv_id: 
- openreview_id: to1VYVar9W
- anthology_id: 
- pdf_url: https://openreview.net/pdf/1261b5bf2bd40e9c3cabc341d1b097ab4ff4d743.pdf
- published: 2025
- keywords: diffusion model, large language model (LLM), iteration complexity, mutual information
