---
title: "Variational Autoencoding Discrete Diffusion with Enhanced Dimensional Correlations Modeling"
authors: ["Tianyu Xie", "Shuchen Xue", "Zijin Feng", "Tianyang Hu", "Jiacheng Sun", "Zhenguo Li", "Cheng Zhang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "yh7MV2V0ba"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/d9115da97549417d4ac54c4d5f1b54dbe8184ddd.pdf"
published: "2026"
categories: []
keywords: ["Masked diffusion models", "Variational autoencoders", "Latent variable models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:51+09:00"
---

# Variational Autoencoding Discrete Diffusion with Enhanced Dimensional Correlations Modeling

## Abstract
Discrete diffusion models have recently shown great promise for modeling complex discrete data, with masked diffusion models (MDMs) offering a compelling trade-off between quality and generation speed. MDMs denoise by progressively unmasking multiple dimensions from an all-masked input, but their performance can degrade when using few denoising steps due to limited modeling of inter-dimensional dependencies. In this paper, we propose Variational Autoencoding Discrete Diffusion (VADD), a novel framework that enhances discrete diffusion with latent variable modeling to implicitly capture correlations among dimensions. By introducing an auxiliary recognition model, VADD enables stable training via variational lower bounds maximization and amortized inference over the training set. Our approach retains the efficiency of traditional MDMs while significantly improving sample quality, especially when the number of denoising steps is small. Empirical results on 2D toy data, pixel-level image generation, and text generation demonstrate that VADD consistently outperforms MDM baselines.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tianyu Xie, Shuchen Xue, Zijin Feng, Tianyang Hu, Jiacheng Sun, Zhenguo Li, Cheng Zhang
- arxiv_id: 
- openreview_id: yh7MV2V0ba
- anthology_id: 
- pdf_url: https://openreview.net/pdf/d9115da97549417d4ac54c4d5f1b54dbe8184ddd.pdf
- published: 2026
- keywords: Masked diffusion models, Variational autoencoders, Latent variable models
