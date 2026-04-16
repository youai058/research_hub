---
title: "Continuous Diffusion Model for Language Modeling"
authors: ["Jaehyeong Jo", "Sung Ju Hwang"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "VGv5y60sXC"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7931af3392de924f0200ce4c4754dc9d4544299e.pdf"
published: "2025"
categories: []
keywords: ["Diffusion language model", "Riemannian diffusion model", "diffusion model for discrete data"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:18+09:00"
---

# Continuous Diffusion Model for Language Modeling

## Abstract
Diffusion models have emerged as a promising alternative to autoregressive models in modeling discrete categorical data. However, diffusion models that directly work on discrete data space fail to fully exploit the power of iterative refinement, as the signals are lost during transitions between discrete states. Existing continuous diffusion models for discrete data underperform compared to discrete methods, and the lack of a clear connection between the two approaches hinders the development of effective diffusion models for discrete data. In this work, we propose a continuous diffusion model for language modeling that incorporates the geometry of the underlying categorical distribution. We establish a connection between the discrete diffusion and continuous flow on the statistical manifold, and building on this analogy, introduce a simple diffusion process that generalizes existing discrete diffusion models. We further propose a simulation-free training framework based on radial symmetry, along with a simple technique to address the high dimensionality of the manifold. Comprehensive experiments on language modeling benchmarks and other modalities show that our method outperforms existing discrete diffusion models and approaches the performance of autoregressive models.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Jaehyeong Jo, Sung Ju Hwang
- arxiv_id: 
- openreview_id: VGv5y60sXC
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7931af3392de924f0200ce4c4754dc9d4544299e.pdf
- published: 2025
- keywords: Diffusion language model, Riemannian diffusion model, diffusion model for discrete data
