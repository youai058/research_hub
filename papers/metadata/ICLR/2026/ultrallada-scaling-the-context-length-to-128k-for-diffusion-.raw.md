---
title: "UltraLLaDA: Scaling the Context Length to 128K for Diffusion Large Language Models"
authors: ["Guangxin He", "Shen Nie", "Fengqi Zhu", "Yuankang Zhao", "Tianyi Bai", "Ran Yan", "Jie Fu", "Chongxuan Li", "Binhang Yuan"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "68DGlhlvD9"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/b785de147694f60da421434160e74899f1be927e.pdf"
published: "2026"
categories: []
keywords: ["diffusion language model; long context LLM"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:56+09:00"
---

# UltraLLaDA: Scaling the Context Length to 128K for Diffusion Large Language Models

## Abstract
Diffusion LLMs have attracted growing interest, with plenty of recent work emphasizing their great potential in various downstream tasks; yet the long‑context behavior of diffusion LLMs remains largely uncharted. We present a case study of post‑training techniques for extending the context window of diffusion LLMs (i.e., LLaDA) without retraining from scratch. We show that a simple modification to the standard Rotary Positional Embeddings (RoPE) extension effectively accommodates the probabilistic modeling inherent in the diffusion process, enabling stable scaling to longer context ranges. We further compare masking strategies used during post‑training and analyze their impact on optimization stability and long‑range recall. Instantiating these insights, we introduce UltraLLaDA, a diffusion LLM with a 128K‑token context window that, in our empirical evaluation on long‑context tasks, significantly outperforms training‑free baselines. Our experimental results highlight the special positional extension as a key lever for scaling diffusion LLMs to extended contexts and offer practical guidance for practitioners seeking 128K‑scale context via efficient post‑training.

## Metadata
- venue: ICLR
- year: 2026
- authors: Guangxin He, Shen Nie, Fengqi Zhu, Yuankang Zhao, Tianyi Bai, Ran Yan, Jie Fu, Chongxuan Li, Binhang Yuan
- arxiv_id: 
- openreview_id: 68DGlhlvD9
- anthology_id: 
- pdf_url: https://openreview.net/pdf/b785de147694f60da421434160e74899f1be927e.pdf
- published: 2026
- keywords: diffusion language model; long context LLM
