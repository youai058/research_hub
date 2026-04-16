---
title: "Scalable Discrete Diffusion Samplers: Combinatorial Optimization and Statistical Physics"
authors: ["Sebastian Sanokowski", "Wilhelm Franz Berghammer", "Haoyu Peter Wang", "Martin Ennemoser", "Sepp Hochreiter", "Sebastian Lehner"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "peNgxpbdxB"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/c1c6dd97f52ae03f5a3ff175c7fac09f33578167.pdf"
published: "2025"
categories: []
keywords: ["Combinatorial Optimization", "Diffusion Models", "Statistical Physics"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:08+09:00"
---

# Scalable Discrete Diffusion Samplers: Combinatorial Optimization and Statistical Physics

## Abstract
Learning to sample from complex unnormalized distributions over discrete domains emerged as a promising research direction with applications in statistical physics, variational inference, and combinatorial optimization. Recent work has demonstrated the potential of diffusion models in this domain. However, existing methods face limitations in memory scaling and thus the number of attainable diffusion steps since they require backpropagation through the entire generative process. To overcome these limitations we introduce two novel training methods for discrete diffusion samplers, one grounded in the policy gradient theorem and the other one leveraging Self-Normalized Neural Importance Sampling (SN-NIS). These methods yield memory-efficient training and achieve state-of-the-art results in unsupervised combinatorial optimization.
Numerous scientific applications additionally require the ability of unbiased sampling. We introduce adaptations of SN-NIS and Neural Markov Chain Monte Carlo that enable for the first time the application of discrete diffusion models to this problem. We validate our methods on Ising model benchmarks and find that they outperform popular autoregressive approaches. Our work opens new avenues for applying diffusion models to a wide range of scientific applications in discrete domains that were hitherto restricted to exact likelihood models.

## Metadata
- venue: ICLR
- year: 2025
- authors: Sebastian Sanokowski, Wilhelm Franz Berghammer, Haoyu Peter Wang, Martin Ennemoser, Sepp Hochreiter, Sebastian Lehner
- arxiv_id: 
- openreview_id: peNgxpbdxB
- anthology_id: 
- pdf_url: https://openreview.net/pdf/c1c6dd97f52ae03f5a3ff175c7fac09f33578167.pdf
- published: 2025
- keywords: Combinatorial Optimization, Diffusion Models, Statistical Physics
