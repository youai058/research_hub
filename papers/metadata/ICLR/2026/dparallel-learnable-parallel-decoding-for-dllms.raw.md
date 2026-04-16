---
title: "dParallel: Learnable Parallel Decoding for dLLMs"
authors: ["Zigeng Chen", "Gongfan Fang", "Xinyin Ma", "Ruonan Yu", "Xinchao Wang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "hVOcstAURb"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/3d681b52afb2dfe4ffef397b67b89d868407ab46.pdf"
published: "2026"
categories: []
keywords: ["diffusion language model", "parallel decoding", "efficiency"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:57+09:00"
---

# dParallel: Learnable Parallel Decoding for dLLMs

## Abstract
Diffusion large language models (dLLMs) have recently drawn considerable attention within the research community as a promising alternative to autoregressive generation, offering parallel token prediction and lower inference latency. Yet, their parallel decoding potential remains largely underexplored, as existing open-source models still require nearly token-length decoding steps to ensure performance. To address this, we introduce dParallel, a simple and effective method that unlocks the inherent parallelism of dLLMs for fast sampling. We identify that the key bottleneck to parallel decoding arises from the sequential certainty convergence for masked tokens. Building on this insight, we introduce the core of our approach: certainty-forcing distillation, a novel training strategy that distills the model to follow its original sampling trajectories while enforcing it to achieve high certainty on masked tokens more rapidly and in parallel. Extensive experiments demonstrate that our method can dramatically reduce the number of decoding steps while maintaining performance. When applied to the LLaDA-8B-Instruct model, dParallel reduces decoding steps from 256 to 30 on GSM8K, achieving an 8.5× speedup without performance degradation. On the MBPP benchmark, it cuts decoding steps from 256 to 24, resulting in a 10.5× speedup while maintaining accuracy.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zigeng Chen, Gongfan Fang, Xinyin Ma, Ruonan Yu, Xinchao Wang
- arxiv_id: 
- openreview_id: hVOcstAURb
- anthology_id: 
- pdf_url: https://openreview.net/pdf/3d681b52afb2dfe4ffef397b67b89d868407ab46.pdf
- published: 2026
- keywords: diffusion language model, parallel decoding, efficiency
