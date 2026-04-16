---
title: "Learnable Sampler Distillation for Discrete Diffusion Models"
authors: ["Feiyang Fu", "Tongxian Guo", "Zhaoqiang Liu"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "spotlight"
arxiv_id: ""
openreview_id: "gMHLQASj11"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f048f8439aafb16ad90b59f9692785006d7ce9ef.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion models", "Efficient sampling", "Sampler distillation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:12+09:00"
---

# Learnable Sampler Distillation for Discrete Diffusion Models

## Abstract
Discrete diffusion models (DDMs) have shown powerful generation ability for discrete data modalities like text and molecules. However, their practical application is hindered by inefficient sampling, requiring a large number of sampling steps. Accelerating DDMs by using larger step sizes typically introduces significant problems in generation quality, as it amplifies the impact of both the compounding decoding error due to factorized predictions and discretization error from numerical approximations, leading to a significant decrease in sampling quality. To address these challenges, we propose learnable sampler distillation (LSD), a novel approach to train fast and high-fidelity samplers for DDMs. LSD employs a distillation approach where a student sampler with a few steps learns to align its intermediate score trajectory with that of a high-quality teacher sampler with numerous steps. This alignment is achieved by optimizing learnable sampler coefficients that adaptively adjust sampling dynamics. Additionally, we further propose LSD+, which also learns time schedules that allocate steps non-uniformly. Experiments across text generation, image generation, and synthetic tasks demonstrate that our proposed approaches outperform existing samplers for DDMs, achieving substantially higher sampling quality with significantly fewer sampling steps.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Feiyang Fu, Tongxian Guo, Zhaoqiang Liu
- arxiv_id: 
- openreview_id: gMHLQASj11
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f048f8439aafb16ad90b59f9692785006d7ce9ef.pdf
- published: 2025
- keywords: Discrete diffusion models, Efficient sampling, Sampler distillation
