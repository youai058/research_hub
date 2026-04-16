---
title: "Dynamic-dLLM: Dynamic Cache-Budget and Adaptive Parallel Decoding for Training-Free Acceleration of Diffusion LLM"
authors: ["Tianyi Wu", "Xiaoxi Sun", "Yanhua Jiao", "Yulin Li", "Yixin Chen", "Yun-Hao Cao", "Yi-Qi Hu", "Zhuotao Tian"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "SdnkB5pGbq"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/a3677b06a5cb679f5940b11ebb1b537da934a9f6.pdf"
published: "2026"
categories: []
keywords: ["dLLMs", "Inference Acceleration"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:51+09:00"
---

# Dynamic-dLLM: Dynamic Cache-Budget and Adaptive Parallel Decoding for Training-Free Acceleration of Diffusion LLM

## Abstract
Diffusion Large Language Models (dLLMs) offer a promising alternative to autoregressive models, excelling in text generation tasks due to their bidirectional attention mechanisms. However, their computational complexity, scaling as $\mathcal{O}(L^3)$ with sequence length $L$, poses significant challenges for long-sequence and real-time applications, primarily due to the lack of compatibility with key-value caching and the non-autoregressive nature of denoising steps. Existing acceleration methods rely on static caching or parallel decoding strategies, which fail to account for the dynamic behavior of token properties across layers and decoding steps. We propose \textbf{Dynamic-dLLM}, a training-free framework that enhances dLLM inference efficiency through two components: Dynamic Cache Updating (DCU), which adaptively allocates cache-update budgets based on layer-wise token dynamics, and Adaptive Parallel Decoding (APD), which dynamically calibrates decoding thresholds to balance generation quality and efficiency. Extensive experiments on models like LLaDA-8B-Instruct, LLaDA-1.5, and Dream-v0-7B-Instruct across benchmarks such as MMLU, GSM8K, and HumanEval demonstrate that Dynamic-dLLM significantly improves inference speed, attaining an average speedup of exceeding 3$\times$ while maintaining performance. Dynamic-dLLM outperforms state-of-the-art acceleration methods and provides a plug-and-play solution for efficient dLLM deployment without compromising performance. Code and models will be made publicly available.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tianyi Wu, Xiaoxi Sun, Yanhua Jiao, Yulin Li, Yixin Chen, Yun-Hao Cao, Yi-Qi Hu, Zhuotao Tian
- arxiv_id: 
- openreview_id: SdnkB5pGbq
- anthology_id: 
- pdf_url: https://openreview.net/pdf/a3677b06a5cb679f5940b11ebb1b537da934a9f6.pdf
- published: 2026
- keywords: dLLMs, Inference Acceleration
