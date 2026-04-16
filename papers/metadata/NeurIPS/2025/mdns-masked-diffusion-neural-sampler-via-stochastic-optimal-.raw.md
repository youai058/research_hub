---
title: "MDNS: Masked Diffusion Neural Sampler via Stochastic Optimal Control"
authors: ["Yuchen Zhu", "Wei Guo", "Jaemoo Choi", "Guan-Horng Liu", "Yongxin Chen", "Molei Tao"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "xIH95kXNR2"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/ab76ee5206908d26803258f6a3404b4728cbe5a3.pdf"
published: "2025"
categories: []
keywords: ["Masked diffusion model", "Continuous-time Markov Chain", "Sampling", "Markov-chain Monte Carlo", "Optimal Control"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:14+09:00"
---

# MDNS: Masked Diffusion Neural Sampler via Stochastic Optimal Control

## Abstract
We study the problem of learning a neural sampler to generate samples from discrete state spaces where the target probability mass function $\pi\propto\mathrm{e}^{-U}$ is known up to a normalizing constant, which is an important task in fields such as statistical physics, machine learning, combinatorial optimization, etc. To better address this challenging task when the state space has a large cardinality and the distribution is multi-modal, we propose **M**asked **D**iffusion **N**eural **S**ampler (**MDNS**), a novel framework for training discrete neural samplers by aligning two path measures through a family of learning objectives, theoretically grounded in the stochastic optimal control of the continuous-time Markov chains. We validate the efficiency and scalability of MDNS through extensive experiments on various distributions with distinct statistical properties, where MDNS learns to accurately sample from the target distributions despite the extremely high problem dimensions and outperforms other learning-based baselines by a large margin. A comprehensive study of ablations and extensions is also provided to demonstrate the efficacy and potential of the proposed framework. Our code is available at https://github.com/yuchen-zhu-zyc/MDNS.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yuchen Zhu, Wei Guo, Jaemoo Choi, Guan-Horng Liu, Yongxin Chen, Molei Tao
- arxiv_id: 
- openreview_id: xIH95kXNR2
- anthology_id: 
- pdf_url: https://openreview.net/pdf/ab76ee5206908d26803258f6a3404b4728cbe5a3.pdf
- published: 2025
- keywords: Masked diffusion model, Continuous-time Markov Chain, Sampling, Markov-chain Monte Carlo, Optimal Control
