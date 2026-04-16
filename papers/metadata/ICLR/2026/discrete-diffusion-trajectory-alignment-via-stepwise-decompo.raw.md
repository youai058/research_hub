---
title: "Discrete Diffusion Trajectory Alignment via Stepwise Decomposition"
authors: ["Jiaqi Han", "Austin Wang", "Minkai Xu", "Wenda Chu", "Meihua Dang", "Haotian Ye", "Huayu Chen", "Yisong Yue", "Stefano Ermon"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "h9b5h69v3p"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e89cd48ba28485192c1f995487c9944123e844ac.pdf"
published: "2026"
categories: []
keywords: ["discrete diffusion models", "preference optimization"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:51+09:00"
---

# Discrete Diffusion Trajectory Alignment via Stepwise Decomposition

## Abstract
Discrete diffusion models have demonstrated great promise in modeling various sequence data, ranging from human language to biological sequences. Inspired by the success of RL in language models, there is growing interest in further improving the models by alignment with a certain reward. In this work, we propose an offline preference optimization method to approach trajectory alignment for discrete diffusion models. Instead of applying the reward on the final output and backpropagating the gradient to the entire denoising process, we decompose the problem into a set of stepwise alignment objectives by matching the per-step posterior. This framework enables efficient diffusion optimization, is compatible with arbitrary reward functions, and importantly, yields an equivalent optimal solution under additive factorization of the trajectory reward. Experiments across multiple domains including DNA sequence design, protein inverse folding, and language modeling consistently demonstrate the superiority of our approach. Notably, it achieves an up to 12\% improvement over the most competitive RL-based baseline in terms of predicted activity on DNA sequence design, and further improves the GSM8K score from 78.6 to 81.2 on LLaDA-8B-Instruct for language modeling.

## Metadata
- venue: ICLR
- year: 2026
- authors: Jiaqi Han, Austin Wang, Minkai Xu, Wenda Chu, Meihua Dang, Haotian Ye, Huayu Chen, Yisong Yue, Stefano Ermon
- arxiv_id: 
- openreview_id: h9b5h69v3p
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e89cd48ba28485192c1f995487c9944123e844ac.pdf
- published: 2026
- keywords: discrete diffusion models, preference optimization
