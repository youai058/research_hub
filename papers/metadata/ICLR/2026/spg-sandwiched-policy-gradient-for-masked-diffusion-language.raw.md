---
title: "SPG: Sandwiched Policy Gradient for Masked Diffusion Language Models"
authors: ["Chenyu Wang", "Paria Rashidinejad", "DiJia Su", "Song Jiang", "Sid Wang", "Siyan Zhao", "Cai Zhou", "Shannon Zejiang Shen", "Feiyu Chen", "Tommi Jaakkola", "Yuandong Tian", "Bo Liu"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "18j5Q49GwN"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/ad00a1b1497e08b38b305a9fbddd778ea005022d.pdf"
published: "2026"
categories: []
keywords: ["Reinforcement Learning", "Diffusion Language Models", "Policy Gradient"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:44+09:00"
---

# SPG: Sandwiched Policy Gradient for Masked Diffusion Language Models

## Abstract
Diffusion large language models (dLLMs) are emerging as an efficient alternative to autoregressive models due to their ability to decode multiple tokens in parallel. However, aligning dLLMs with human preferences or task-specific rewards via reinforcement learning (RL) is challenging because their intractable log-likelihood precludes the direct application of standard policy gradient methods. While prior work uses surrogates like the evidence lower bound (ELBO), these one-sided approximations can introduce significant policy gradient bias. To address this, we propose the Sandwiched Policy Gradient (SPG) that leverages both an upper and a lower bound of the true log-likelihood. Experiments show that SPG significantly outperforms baselines based on ELBO or one-step estimation. Specifically, SPG improves the accuracy over state-of-the-art RL methods for dLLMs by 3.6% on GSM8K, 2.6% on MATH500, 18.4% on Countdown, and 27.0% on Sudoku.

## Metadata
- venue: ICLR
- year: 2026
- authors: Chenyu Wang, Paria Rashidinejad, DiJia Su, Song Jiang, Sid Wang, Siyan Zhao, Cai Zhou, Shannon Zejiang Shen, Feiyu Chen, Tommi Jaakkola, Yuandong Tian, Bo Liu
- arxiv_id: 
- openreview_id: 18j5Q49GwN
- anthology_id: 
- pdf_url: https://openreview.net/pdf/ad00a1b1497e08b38b305a9fbddd778ea005022d.pdf
- published: 2026
- keywords: Reinforcement Learning, Diffusion Language Models, Policy Gradient
