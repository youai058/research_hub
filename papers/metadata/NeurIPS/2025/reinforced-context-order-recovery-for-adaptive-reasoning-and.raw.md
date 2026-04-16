---
title: "Reinforced Context Order Recovery for Adaptive Reasoning and Planning"
authors: ["Long Ma", "Fangwei Zhong", "Yizhou Wang"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "jbLLxhnoty"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/85bc3d2231d68a574ec7251f917762390e01a2b6.pdf"
published: "2025"
categories: []
keywords: ["Adaptive Token Order", "Autoregressive Models", "Diffusion Models", "Reinforcement Learning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:20+09:00"
---

# Reinforced Context Order Recovery for Adaptive Reasoning and Planning

## Abstract
Modern causal language models, followed by rapid developments in discrete diffusion models, can now produce a wide variety of interesting and useful content. However, these families of models are predominantly trained to output tokens with a fixed (left-to-right) or random order, which may deviate from the logical order in which tokens are generated originally. In this paper, we observe that current causal and diffusion models encounter difficulties in problems that require adaptive token generation orders to solve tractably, which we characterize with the $\mathcal{V}$-information framework. Motivated by this, we propose Reinforced Context Order Recovery (ReCOR), a reinforcement-learning-based framework to extract adaptive, data-dependent token generation orders from text data without annotations. Self-supervised by token prediction statistics, ReCOR estimates the hardness of predicting every unfilled token and adaptively selects the next token during both training and inference. Experiments on challenging reasoning and planning datasets demonstrate the superior performance of ReCOR compared with baselines, sometimes outperforming oracle models supervised with the ground-truth order.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Long Ma, Fangwei Zhong, Yizhou Wang
- arxiv_id: 
- openreview_id: jbLLxhnoty
- anthology_id: 
- pdf_url: https://openreview.net/pdf/85bc3d2231d68a574ec7251f917762390e01a2b6.pdf
- published: 2025
- keywords: Adaptive Token Order, Autoregressive Models, Diffusion Models, Reinforcement Learning
