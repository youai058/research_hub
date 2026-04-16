---
title: "MRO: Enhancing Reasoning in Diffusion Language Models via Multi-Reward Optimization"
authors: ["Chenglong Wang", "Yang Gan", "Hang Zhou", "Chi Hu", "Yongyu Mu", "Kai Song", "MuRun Yang", "Bei Li", "Chunliang Zhang", "Tongran Liu", "JingBo Zhu", "Zhengtao Yu", "Tong Xiao"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ZTfqehfcEJ"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/8a2cdfdf8b96531a75a4528879d3a424b22f3a41.pdf"
published: "2025"
categories: []
keywords: ["Generative Model", "Language Model", "Reasoning", "Diffusion Language Model", "Reward Optimization"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:13+09:00"
---

# MRO: Enhancing Reasoning in Diffusion Language Models via Multi-Reward Optimization

## Abstract
Recent advances in diffusion language models (DLMs) have presented a promising alternative to traditional autoregressive large language models (LLMs). However, DLMs still lag behind LLMs in reasoning performance, especially as the number of denoising steps decreases. Our analysis reveals that this shortcoming arises primarily from the independent generation of masked tokens across denoising steps, which fails to capture the token correlation. In this paper, we define two types of token correlation: intra-sequence correlation and inter-sequence correlation, and demonstrate that enhancing these correlations improves reasoning performance. To this end, we propose a Multi-Reward Optimization (MRO) approach, which encourages DLMs to consider the token correlation during the denoising process. More specifically, our MRO approach leverages test-time scaling, reject sampling, and reinforcement learning to directly optimize the token correlation with multiple elaborate rewards. Additionally, we introduce group step and importance sampling strategies to mitigate reward variance and enhance sampling efficiency. Through extensive experiments, we demonstrate that MRO not only improves reasoning performance but also achieves significant sampling speedups while maintaining high performance on reasoning benchmarks.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Chenglong Wang, Yang Gan, Hang Zhou, Chi Hu, Yongyu Mu, Kai Song, MuRun Yang, Bei Li, Chunliang Zhang, Tongran Liu, JingBo Zhu, Zhengtao Yu, Tong Xiao
- arxiv_id: 
- openreview_id: ZTfqehfcEJ
- anthology_id: 
- pdf_url: https://openreview.net/pdf/8a2cdfdf8b96531a75a4528879d3a424b22f3a41.pdf
- published: 2025
- keywords: Generative Model, Language Model, Reasoning, Diffusion Language Model, Reward Optimization
