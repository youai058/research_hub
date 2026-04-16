---
title: "FlashDLM: Accelerating Diffusion Language Model Inference via Efficient KV Caching and Guided Diffusion"
authors: ["Zhanqiu Hu", "Jian Meng", "Yash Akhauri", "Mohamed S. Abdelfattah", "Jae-sun Seo", "Zhiru Zhang", "Udit Gupta"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "KUfKvlX3VY"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f715cbedc778ae22b0f270f0ffd038694a2a7913.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Model", "Diffusion Language Model", "Inference Speed", "Language Models", "Efficient Inference"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:47+09:00"
---

# FlashDLM: Accelerating Diffusion Language Model Inference via Efficient KV Caching and Guided Diffusion

## Abstract
Diffusion language models offer parallel token generation and inherent bidirectionality, promising more efficient and powerful sequence modeling compared to autoregressive approaches. However, state-of-the-art diffusion models (e.g., Dream 7B, LLaDA 8B) suffer from slow inference. While they match the quality of similarly sized Autoregressive (AR) Models (e.g., Qwen2.5 7B, Llama3 8B), their iterative denoising requires multiple full-sequence forward passes, resulting in high computational costs and latency, particularly for long input prompts and long-context scenarios. Furthermore, parallel token generation introduces token incoherence problems, and current sampling heuristics suffer from significant quality drops with decreasing denoising steps. We address these limitations with two training-free techniques. First, we propose *FreeCache*, a Key-Value (KV) approximation caching technique that reuses stable KV projections across denoising steps, effectively reducing the computational cost of DLM inference. 
Second, we introduce *Guided Diffusion*, a training-free method that uses a lightweight pretrained autoregressive model to supervise token unmasking, dramatically reducing the total number of denoising iterations without sacrificing quality.
We conduct extensive evaluations on open-source reasoning benchmarks, and our combined methods deliver an average of 12.14$\times$ end-to-end speedup across various tasks with negligible accuracy degradation. For the first time, diffusion language models achieve a comparable and even faster latency as the widely adopted autoregressive models. Our work successfully paved the way for scaling up the diffusion language model to a broader scope of applications across different domains. Our code and implementation are available at 
https://github.com/ZhanqiuHu/flash-dlm-experimental.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zhanqiu Hu, Jian Meng, Yash Akhauri, Mohamed S. Abdelfattah, Jae-sun Seo, Zhiru Zhang, Udit Gupta
- arxiv_id: 
- openreview_id: KUfKvlX3VY
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f715cbedc778ae22b0f270f0ffd038694a2a7913.pdf
- published: 2026
- keywords: Diffusion Model, Diffusion Language Model, Inference Speed, Language Models, Efficient Inference
