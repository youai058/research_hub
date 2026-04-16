---
title: "Diffusion LLMs Can Do Faster-Than-AR Inference via Discrete Diffusion Forcing"
authors: ["Xu Wang", "Chenkai Xu", "Yijie Jin", "Jiachun Jin", "Hao Zhang", "Kai Yu", "Zhijie Deng"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "t5uLZSRjhF"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/8c334f769df9e5a9bf4b042fd7eba800553f48d3.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Large Language Models", "Discrete Diffusion Models", "Inference Acceleration", "KV Cache", "AR-Diffusion Hybrid"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:53+09:00"
---

# Diffusion LLMs Can Do Faster-Than-AR Inference via Discrete Diffusion Forcing

## Abstract
Diffusion Large Language Models (dLLMs) have emerged as a promising alternative to autoregressive (AR) LLMs for text generation, with the potential to decode multiple tokens in a single iteration. However, none of the existing open-source dLLMs have achieved superior inference speed over AR LLMs of similar size.  This paper breaks this barrier based on a simple and effective strategy named discrete diffusion forcing (D2F). D2F equips dLLMs with two key capabilities: (1) block-wise autoregressive generation to enable KV cache utilization; (2) prediction of following tokens without requiring completion of prior blocks for inter-block parallel decoding. In this way, the vanilla dLLMs are refurbished into an AR-diffusion hybrid paradigm for efficient inference. D2F can be implemented with an asymmetric distillation process based on pre-trained dLLMs to achieve rapid convergence.We further propose a pipelined parallel decoding algorithm, which enables a trade-off between efficiency and efficacy. Empirically, D2F dLLMs achieve more than $\mathbf{2.5\times}$ inference speed than LLaMA3 and Qwen2.5 on GSM8K. Compared to the vanilla dLLMs like LLaDA and Dream, the acceleration can be more than $\mathbf{50\times}$ while maintaining comparable output quality.

## Metadata
- venue: ICLR
- year: 2026
- authors: Xu Wang, Chenkai Xu, Yijie Jin, Jiachun Jin, Hao Zhang, Kai Yu, Zhijie Deng
- arxiv_id: 
- openreview_id: t5uLZSRjhF
- anthology_id: 
- pdf_url: https://openreview.net/pdf/8c334f769df9e5a9bf4b042fd7eba800553f48d3.pdf
- published: 2026
- keywords: Diffusion Large Language Models, Discrete Diffusion Models, Inference Acceleration, KV Cache, AR-Diffusion Hybrid
