---
title: "Steering Masked Discrete Diffusion Models via Discrete Denoising Posterior Prediction"
authors: ["Jarrid Rector-Brooks", "Mohsin Hasan", "Zhangzhi Peng", "Cheng-Hao Liu", "Sarthak Mittal", "Nouha Dziri", "Michael M. Bronstein", "Pranam Chatterjee", "Alexander Tong", "Joey Bose"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Ombm8S40zN"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/fdbf2b5cc495ab45b989b6184bdf297239b14f0c.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion models", "language modeling", "probabilistic inference"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:09+09:00"
---

# Steering Masked Discrete Diffusion Models via Discrete Denoising Posterior Prediction

## Abstract
Generative modeling of discrete data underlies important applications spanning text-based agents like ChatGPT to the design of the very building blocks of life in protein sequences. However, application domains need to exert control over the generated data by steering the generative process—typically via RLHF—to satisfy a specified property, reward, or affinity metric. In this paper, we study the problem of steering Masked Diffusion Models (MDMs), a recent class of discrete diffusion models that offer a compelling alternative to traditional autoregressive models. We introduce Discrete Denoising Posterior Prediction (DDPP), a novel framework that casts the task of steering pretrained MDMs as a problem of probabilistic inference by learning to sample from a target Bayesian posterior. Our DDPP framework leads to a family of three novel objectives that are all simulation-free, and thus scalable while applying to general non-differentiable reward functions. Empirically, we instantiate DDPP by steering MDMs to perform class-conditional pixel-level image modeling, RLHF-based alignment of MDMs using text based rewards, and finetuning protein language models to generate more diverse secondary structures and shorter proteins. We substantiate our designs via wet-lab validation, where we observe transient expression of reward-optimized protein sequences.

## Metadata
- venue: ICLR
- year: 2025
- authors: Jarrid Rector-Brooks, Mohsin Hasan, Zhangzhi Peng, Cheng-Hao Liu, Sarthak Mittal, Nouha Dziri, Michael M. Bronstein, Pranam Chatterjee, Alexander Tong, Joey Bose
- arxiv_id: 
- openreview_id: Ombm8S40zN
- anthology_id: 
- pdf_url: https://openreview.net/pdf/fdbf2b5cc495ab45b989b6184bdf297239b14f0c.pdf
- published: 2025
- keywords: Discrete diffusion models, language modeling, probabilistic inference
