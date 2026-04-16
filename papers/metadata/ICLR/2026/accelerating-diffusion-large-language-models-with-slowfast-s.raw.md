---
title: "Accelerating Diffusion Large Language Models with SlowFast Sampling: The Three Golden Principles"
authors: ["Qingyan Wei", "Yaojie Zhang", "Zhiyuan Liu", "Puyu Zeng", "Yuxuan Wang", "Biqing Qi", "Dongrui Liu", "Linfeng Zhang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Uh17FiwF4q"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/97ccd6169e79c58f4d626e84555e216589275c6d.pdf"
published: "2026"
categories: []
keywords: ["Large Language Models", "Diffusion Models", "Model Acceleration", "Adaptive Sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:56+09:00"
---

# Accelerating Diffusion Large Language Models with SlowFast Sampling: The Three Golden Principles

## Abstract
Diffusion-based language models (dLLMs) have emerged as a promising alternative to traditional autoregressive LLMs by enabling parallel token generation and significantly reducing inference latency. However, existing sampling strategies for dLLMs, such as confidence-based or semi-autoregressive decoding, often suffer from static behavior, leading to suboptimal efficiency and limited flexibility. In this paper, we propose SlowFast Sampling, a novel dynamic sampling strategy that adaptively alternates between exploratory and accelerated decoding stages. Our method is guided by three golden principles: certainty principle, convergence principle, and positional principle, which govern when and where tokens can be confidently and efficiently decoded. We further integrate our strategy with dLLM-Cache to reduce redundant computation. Extensive experiments across benchmarks and models show that SlowFast Sampling achieves up to 15.63× speedup on LLaDA with minimal accuracy drop, and up to 34.22× when combined with caching. Notably, our approach outperforms strong autoregressive baselines like LLaMA3 8B in throughput, demonstrating that well-designed sampling can unlock the full potential of dLLMs for fast and high-quality generation.

## Metadata
- venue: ICLR
- year: 2026
- authors: Qingyan Wei, Yaojie Zhang, Zhiyuan Liu, Puyu Zeng, Yuxuan Wang, Biqing Qi, Dongrui Liu, Linfeng Zhang
- arxiv_id: 
- openreview_id: Uh17FiwF4q
- anthology_id: 
- pdf_url: https://openreview.net/pdf/97ccd6169e79c58f4d626e84555e216589275c6d.pdf
- published: 2026
- keywords: Large Language Models, Diffusion Models, Model Acceleration, Adaptive Sampling
