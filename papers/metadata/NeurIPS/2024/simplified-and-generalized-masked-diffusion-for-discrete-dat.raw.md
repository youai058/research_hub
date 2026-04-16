---
title: "Simplified and Generalized Masked Diffusion for Discrete Data"
authors: ["Jiaxin Shi", "Kehang Han", "Zhe Wang", "Arnaud Doucet", "Michalis Titsias"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "xcqSOfHt4g"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/af16c0e21b31a4aa92236ff91bd4af0bfda1a2c9.pdf"
published: "2024"
categories: []
keywords: ["diffusion", "discrete", "masked diffusion", "absorbing diffusion", "diffusion model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:32+09:00"
---

# Simplified and Generalized Masked Diffusion for Discrete Data

## Abstract
Masked (or absorbing) diffusion is actively explored as an alternative to autoregressive models for generative modeling of discrete data. However, existing work in this area has been hindered by unnecessarily complex model formulations and unclear relationships between different perspectives, leading to suboptimal parameterization, training objectives, and ad hoc adjustments to counteract these issues. In this work, we aim to provide a simple and general framework that unlocks the full potential of masked diffusion models. We show that the continuous-time variational objective of masked diffusion models is a simple weighted integral of cross-entropy losses. Our framework also enables training generalized masked diffusion models with state-dependent masking schedules. When evaluated by perplexity, our models trained on OpenWebText surpass prior diffusion language models at GPT-2 scale and demonstrate superior performance on 4 out of 5 zero-shot language modeling tasks. Furthermore, our models vastly outperform previous discrete diffusion models on pixel-level image modeling, achieving 2.75 (CIFAR-10) and 3.40 (ImageNet 64x64) bits per dimension that are better than autoregressive models of similar sizes.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Jiaxin Shi, Kehang Han, Zhe Wang, Arnaud Doucet, Michalis Titsias
- arxiv_id: 
- openreview_id: xcqSOfHt4g
- anthology_id: 
- pdf_url: https://openreview.net/pdf/af16c0e21b31a4aa92236ff91bd4af0bfda1a2c9.pdf
- published: 2024
- keywords: diffusion, discrete, masked diffusion, absorbing diffusion, diffusion model
