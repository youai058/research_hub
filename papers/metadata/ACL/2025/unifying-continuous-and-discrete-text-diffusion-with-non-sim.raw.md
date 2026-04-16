---
title: "Unifying Continuous and Discrete Text Diffusion with Non-simultaneous Diffusion Processes"
authors: ["Bocheng Li", "Zhujin Gao", "Linli Xu"]
venue: "ACL"
year: 2025
venue_class: "whitelist"
presentation_type: ""
arxiv_id: ""
openreview_id: ""
anthology_id: "2025.acl-long.565"
pdf_url: "https://aclanthology.org/2025.acl-long.565.pdf"
published: "2025"
categories: []
keywords: []
venue_source: "anthology"
hunter_fetched: "2026-04-16T21:25:27+09:00"
---

# Unifying Continuous and Discrete Text Diffusion with Non-simultaneous Diffusion Processes

## Abstract
Diffusion models have emerged as a promising approach for text generation, with recent works falling into two main categories: discrete and continuous diffusion models. Discrete diffusion models apply token corruption independently using categorical distributions, allowing for different diffusion progress across tokens but lacking fine-grained control. Continuous diffusion models map tokens to continuous spaces and apply fine-grained noise, but the diffusion progress is uniform across tokens, limiting their ability to capture semantic nuances. To address these limitations, we propose Non-simultaneous Continuous Diffusion Models (NeoDiff), a novel diffusion model that integrates the strengths of both discrete and continuous approaches. NeoDiff introduces a Poisson diffusion process for the forward process, enabling a flexible and fine-grained noising paradigm, and employs a time predictor for the reverse process to adaptively modulate the denoising progress based on token semantics. Furthermore, NeoDiff utilizes an optimized schedule for inference to ensure more precise noise control and improved performance. Our approach unifies the theories of discrete and continuous diffusion models, offering a more principled and effective framework for text generation. Experimental results on several text generation tasks demonstrate NeoDiff’s superior performance compared to baselines of non-autoregressive continuous and discrete diffusion models, iterative-based methods and autoregressive diffusion-based methods. These results highlight NeoDiff’s potential as a powerful tool for generating high-quality text and advancing the field of diffusion-based text generation.

## Metadata
- venue: ACL
- year: 2025
- authors: Bocheng Li, Zhujin Gao, Linli Xu
- arxiv_id: 
- openreview_id: 
- anthology_id: 2025.acl-long.565
- pdf_url: https://aclanthology.org/2025.acl-long.565.pdf
- published: 2025
