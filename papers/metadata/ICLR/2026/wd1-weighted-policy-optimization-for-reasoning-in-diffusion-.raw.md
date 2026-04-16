---
title: "wd1:  Weighted Policy Optimization for Reasoning in Diffusion Language Models"
authors: ["Xiaohang Tang", "Rares Dolga", "Sangwoong Yoon", "Ilija Bogunovic"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "L2rfd2Czbj"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/42abd0057335b06da8ab8395afdc26513b2f0868.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Language Models", "Reinforcement Learning", "Reasoning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:54+09:00"
---

# wd1:  Weighted Policy Optimization for Reasoning in Diffusion Language Models

## Abstract
Improving the reasoning capabilities of diffusion-based large language models (dLLMs) through reinforcement learning (RL) remains an open problem. The intractability of dLLMs likelihood function necessitates approximating the current, old, and reference policy likelihoods at each policy optimization step. This reliance introduces additional computational overhead, and can lead to large variance and estimation error in RL objective -- particularly in computing the policy ratio for importance sampling. To mitigate these issues, we introduce wd1, a novel ratio-free policy optimization approach that reformulates the RL objective as a weighted log-likelihood, requiring only a single approximation for the current parametrized policy likelihood. We formally show that our proposed method can be interpreted as energy-guided discrete diffusion training combined with negative sample unlearning, thereby confirming its theoretical soundness. In experiments on LLaDA-8B model, wd1 outperforms diffusion-based GRPO (d1) while requiring lower computational cost, achieving up to a +59\% improvement in accuracy. Furthermore, we extend wd1 to denoising-stepwise weighted policy optimization (wd1++), achieving state-of-the-art math performance of 44.2\% on MATH500 and 84.5\% on GSM8K with only 20 RL training steps.

## Metadata
- venue: ICLR
- year: 2026
- authors: Xiaohang Tang, Rares Dolga, Sangwoong Yoon, Ilija Bogunovic
- arxiv_id: 
- openreview_id: L2rfd2Czbj
- anthology_id: 
- pdf_url: https://openreview.net/pdf/42abd0057335b06da8ab8395afdc26513b2f0868.pdf
- published: 2026
- keywords: Diffusion Language Models, Reinforcement Learning, Reasoning
