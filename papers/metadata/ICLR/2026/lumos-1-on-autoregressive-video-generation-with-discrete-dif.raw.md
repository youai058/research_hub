---
title: "Lumos-1: On Autoregressive Video Generation with Discrete Diffusion from a Unified Model Perspective"
authors: ["Hangjie Yuan", "Weihua Chen", "Jun CEN", "Hu Yu", "Jingyun Liang", "Shuning Chang", "Zhihui Lin", "Tao Feng", "Pengwei Liu", "Jiazheng Xing", "Hao Luo", "Jiasheng Tang", "Fan Wang", "Yi Yang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "wWAxwSCKR2"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/44de52e5916b421f6888512afe887d3a303aac64.pdf"
published: "2026"
categories: []
keywords: ["Video generation", "autoregressive models", "unified models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:57+09:00"
---

# Lumos-1: On Autoregressive Video Generation with Discrete Diffusion from a Unified Model Perspective

## Abstract
Autoregressive large language models (LLMs) have unified a vast range of language tasks, inspiring preliminary efforts in autoregressive (AR) video generation. Existing AR video generators either diverge from standard LLM architectures, depend on bulky external text encoders, or incur prohibitive latency due to next-token decoding. In this paper, we introduce Lumos-1, an LLM-based unified model for AR video generation with efficient discrete diffusion. Firstly, to fit videos with LLMs, we identify that 1D RoPE is ill-suited for visual spatiotemporal correlation modeling, and while demonstrated to be useful, naive 3D RoPE exhibits imbalanced frequency spectra. Therefore, we propose MM‑RoPE, which preserves the original textual RoPE while seamlessly accommodating video data with comprehensive frequency spectra and scaled 3D positions. Secondly, to fit the video data's nature and overcome the inefficiency of next-token decoding, we adopt a parallel and mask-based discrete diffusion with the intra-frame bidirectional and inter-frame causal attention masks. Based on this attention mask, we uncover the frame‑wise loss imbalance issue caused by spatial information redundancy and propose Autoregressive Discrete Diffusion Forcing, which introduces temporal tube masking during training with a compatible inference‑time masking policy to avoid quality degradation. Despite using only 48 GPUs for pre-training, limited data and a discrete tokenizer, Lumos-1 achieves results surpassing those of Show-o2 on GenEval, COSMOS-Video2World on VBench-I2V, and OpenSoraPlan on VBench-T2V.

## Metadata
- venue: ICLR
- year: 2026
- authors: Hangjie Yuan, Weihua Chen, Jun CEN, Hu Yu, Jingyun Liang, Shuning Chang, Zhihui Lin, Tao Feng, Pengwei Liu, Jiazheng Xing, Hao Luo, Jiasheng Tang, Fan Wang, Yi Yang
- arxiv_id: 
- openreview_id: wWAxwSCKR2
- anthology_id: 
- pdf_url: https://openreview.net/pdf/44de52e5916b421f6888512afe887d3a303aac64.pdf
- published: 2026
- keywords: Video generation, autoregressive models, unified models
