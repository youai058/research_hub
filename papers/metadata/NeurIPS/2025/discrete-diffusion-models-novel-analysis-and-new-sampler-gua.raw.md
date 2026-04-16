---
title: "Discrete Diffusion Models: Novel Analysis and New Sampler Guarantees"
authors: ["Yuchen Liang", "Yingbin Liang", "Lifeng Lai", "Ness Shroff"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "fDl6RolijS"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/34f7f7e3e32c7b7be8f84c901fe7c10d3eb1e454.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion models", "convergence analysis", "tau-leaping", "Euler method", "Tweedie tau-leaping"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:17+09:00"
---

# Discrete Diffusion Models: Novel Analysis and New Sampler Guarantees

## Abstract
Discrete diffusion models have recently gained significant prominence in applications involving natural language and graph data. A key factor influencing their effectiveness is the efficiency of discretized samplers. Among these, $\tau$-leaping samplers have become particularly popular due to their theoretical and empirical success. However, existing theoretical analyses of $\tau$-leaping often rely on somewhat restrictive and difficult-to-verify regularity assumptions, and their convergence bounds contain quadratic dependence on the vocabulary size. In this work, we introduce a new analytical approach for discrete diffusion models that removes the need for such assumptions. For the standard $\tau$-leaping method, we establish convergence guarantees in KL divergence that scale linearly with vocabulary size, improving upon prior results with quadratic dependence. Our approach is also more broadly applicable: it provides the first convergence guarantees for other widely used samplers, including the Euler method and Tweedie $\tau$-leaping. Central to our approach is a novel technique based on differential inequalities, offering a more flexible alternative to the traditional Girsanov change-of-measure methods. This technique may also be of independent interest for the analysis of other stochastic processes.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yuchen Liang, Yingbin Liang, Lifeng Lai, Ness Shroff
- arxiv_id: 
- openreview_id: fDl6RolijS
- anthology_id: 
- pdf_url: https://openreview.net/pdf/34f7f7e3e32c7b7be8f84c901fe7c10d3eb1e454.pdf
- published: 2025
- keywords: Discrete diffusion models, convergence analysis, tau-leaping, Euler method, Tweedie tau-leaping
