---
title: "Principled RL for Diffusion LLMs Emerges from a Sequence-Level Perspective"
authors: ["Jingyang Ou", "Jiaqi Han", "Minkai Xu", "Shaoxuan Xu", "Jianwen Xie", "Stefano Ermon", "Yi Wu", "Chongxuan Li"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "S5YeC9llIL"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/cb07b35d1d115bf1c1c2f482c828e4e207e6f03e.pdf"
published: "2026"
categories: []
keywords: ["masked diffusion models", "diffusion language models", "reinforcement learning", "GRPO", "dLLMs"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:50+09:00"
---

# Principled RL for Diffusion LLMs Emerges from a Sequence-Level Perspective

## Abstract
Reinforcement Learning (RL) has proven highly effective for autoregressive language models, but adapting these methods to diffusion large language models (dLLMs) presents fundamental challenges. The core difficulty lies in likelihood approximation: while autoregressive models naturally provide token-level conditional probabilities essential for token-level RL objectives (e.g., GRPO), dLLMs generate sequences through iterative non-autoregressive denoising steps that lack this factorization. To address this fundamental mismatch, we propose ELBO-based Sequence-level Policy Optimization (ESPO), a principled RL framework that treats entire sequence generation as a single action and uses the ELBO as a tractable sequence-level likelihood proxy. Our method incorporates per-token normalization of importance ratios and robust KL-divergence estimation to ensure stable large-scale training.  Extensive experiments on mathematical reasoning, coding, and planning tasks demonstrate that ESPO significantly outperforms token-level baselines, achieving dramatic improvements of 20-40 points on the Countdown task, while maintaining consistent gains on math and coding benchmarks. Our approach establishes sequence-level optimization as a principled and empirically effective paradigm for RL in dLLMs.

## Metadata
- venue: ICLR
- year: 2026
- authors: Jingyang Ou, Jiaqi Han, Minkai Xu, Shaoxuan Xu, Jianwen Xie, Stefano Ermon, Yi Wu, Chongxuan Li
- arxiv_id: 
- openreview_id: S5YeC9llIL
- anthology_id: 
- pdf_url: https://openreview.net/pdf/cb07b35d1d115bf1c1c2f482c828e4e207e6f03e.pdf
- published: 2026
- keywords: masked diffusion models, diffusion language models, reinforcement learning, GRPO, dLLMs
