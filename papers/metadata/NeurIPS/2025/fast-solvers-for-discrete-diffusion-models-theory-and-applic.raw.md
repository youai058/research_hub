---
title: "Fast Solvers for Discrete Diffusion Models: Theory and Applications of High-Order Algorithms"
authors: ["Yinuo Ren", "Haoxuan Chen", "Yuchen Zhu", "Wei Guo", "Yongxin Chen", "Grant M. Rotskoff", "Molei Tao", "Lexing Ying"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "OuklL6Q3sO"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/2ed15ff16a97abb82427e599a4fc70d666c7ff74.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion model", "fast solver", "high-order scheme", "Runge-Kutta method"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:18+09:00"
---

# Fast Solvers for Discrete Diffusion Models: Theory and Applications of High-Order Algorithms

## Abstract
Discrete diffusion models have emerged as a powerful generative modeling framework for discrete data with successful applications spanning from text generation to image synthesis. However, their deployment faces challenges due to the high dimensionality of the state space, necessitating the development of efficient inference algorithms. Current inference approaches mainly fall into two categories: exact simulation and approximate methods such as $\tau$-leaping. While exact methods suffer from unpredictable inference time and redundant function evaluations, $\tau$-leaping is limited by its first-order accuracy. In this work, we advance the latter category by tailoring the first extension of high-order numerical inference schemes to discrete diffusion models, enabling larger step sizes while reducing error. We rigorously analyze the proposed schemes and establish the second-order accuracy of the $\theta$-Trapezoidal method in KL divergence. Empirical evaluations on GSM8K-level math-reasoning, GPT-2-level text, and ImageNet-level image generation tasks demonstrate that our method achieves superior sample quality compared to existing approaches under equivalent computational constraints, with consistent performance gains across models ranging from 200M to 8B. Our code is available at https://github.com/yuchen-zhu-zyc/DiscreteFastSolver

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yinuo Ren, Haoxuan Chen, Yuchen Zhu, Wei Guo, Yongxin Chen, Grant M. Rotskoff, Molei Tao, Lexing Ying
- arxiv_id: 
- openreview_id: OuklL6Q3sO
- anthology_id: 
- pdf_url: https://openreview.net/pdf/2ed15ff16a97abb82427e599a4fc70d666c7ff74.pdf
- published: 2025
- keywords: Discrete diffusion model, fast solver, high-order scheme, Runge-Kutta method
