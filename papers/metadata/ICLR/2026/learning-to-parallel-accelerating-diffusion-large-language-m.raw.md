---
title: "Learning to Parallel: Accelerating Diffusion Large Language Models via Learnable Parallel Decoding"
authors: ["Wenrui Bao", "Zhiben Chen", "Dan Xu", "Yuzhang Shang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "bFJ8Sdr224"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/56e6c080c699a8d88e370d5a31acc90e6dc79f02.pdf"
published: "2026"
categories: []
keywords: ["Diffusion LLM"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:47+09:00"
---

# Learning to Parallel: Accelerating Diffusion Large Language Models via Learnable Parallel Decoding

## Abstract
Autoregressive decoding in large language models (LLMs) requires $\mathcal{O}(n)$ sequential steps for $n$ tokens, fundamentally limiting inference throughput. Recent diffusion-based LLMs (dLLMs) enable parallel token generation through iterative denoising. However, current parallel decoding strategies rely on fixed, input-agnostic heuristics (e.g., confidence thresholds), which fail to adapt to input-specific characteristics, resulting in suboptimal speed-quality trade-offs across diverse NLP tasks. In this work, we explore a more flexible and dynamic approach to parallel decoding. We propose **Learning to Parallel Decode (Learn2PD)**, a framework that trains a lightweight and adaptive filter model to predict, for each token position, whether the current prediction matches the final output. This learned filter approximates an oracle parallel decoding strategy that unmasks tokens only when correctly predicted. Importantly, the filter model is learned in a post-training manner, requiring only a small amount of computation to optimize it (minute-level GPU time). Additionally, we introduce **End-of-Text Prediction (EoTP)** to detect decoding completion at the end of sequence, avoiding redundant decoding of padding tokens. Experiments on the LLaDA benchmark demonstrate that our method achieves up to **22.58×** speedup without any performance drop, and up to **57.51×** when combined with KV-Cache.

## Metadata
- venue: ICLR
- year: 2026
- authors: Wenrui Bao, Zhiben Chen, Dan Xu, Yuzhang Shang
- arxiv_id: 
- openreview_id: bFJ8Sdr224
- anthology_id: 
- pdf_url: https://openreview.net/pdf/56e6c080c699a8d88e370d5a31acc90e6dc79f02.pdf
- published: 2026
- keywords: Diffusion LLM
