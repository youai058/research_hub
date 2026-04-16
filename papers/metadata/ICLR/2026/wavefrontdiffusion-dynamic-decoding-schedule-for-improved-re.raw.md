---
title: "WavefrontDiffusion: Dynamic Decoding Schedule for Improved Reasoning"
authors: ["Haojin Yang", "Rui Hu", "Zequn Sun", "Rui Zhou", "Yujun Cai", "Yiwei Wang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "4smJ6zY7vy"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/98e1bb78ededa6455354d24917ed663346846830.pdf"
published: "2026"
categories: []
keywords: ["diffusion language models", "dynamic decoding"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:54+09:00"
---

# WavefrontDiffusion: Dynamic Decoding Schedule for Improved Reasoning

## Abstract
Diffusion Language Models (DLMs) have shown strong potential for text generation and are becoming a competitive alternative to autoregressive models. 
The denoising strategy plays an important role in determining the quality of their outputs.
Mainstream denoising strategies include Standard Diffusion and BlockDiffusion. 
Standard Diffusion performs global denoising without restricting the update range, often finalizing incomplete context and causing premature end-of-sequence predictions. 
BlockDiffusion updates fixed-size blocks in a preset order, but its rigid structure can break apart coherent semantic units and disrupt reasoning. 
We present WavefrontDiffusion, a dynamic decoding approach that expands a wavefront of active tokens outward from finalized positions. 
This adaptive process follows the natural flow of semantic structure while keeping computational cost equal to block-based methods. 
Across four benchmarks in reasoning and code generation, WavefrontDiffusion achieves state-of-the-art performance while producing outputs with higher semantic fidelity, showing the value of adaptive scheduling for more coherent and efficient generation.

## Metadata
- venue: ICLR
- year: 2026
- authors: Haojin Yang, Rui Hu, Zequn Sun, Rui Zhou, Yujun Cai, Yiwei Wang
- arxiv_id: 
- openreview_id: 4smJ6zY7vy
- anthology_id: 
- pdf_url: https://openreview.net/pdf/98e1bb78ededa6455354d24917ed663346846830.pdf
- published: 2026
- keywords: diffusion language models, dynamic decoding
