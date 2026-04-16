---
title: "Think while You Generate: Discrete Diffusion with Planned Denoising"
authors: ["Sulin Liu", "Juno Nam", "Andrew Campbell", "Hannes Stark", "Yilun Xu", "Tommi Jaakkola", "Rafael Gomez-Bombarelli"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "MJNywBdSDy"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/80ba8dee1a9d549d30d6ce7019e5988875116829.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion", "generative models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:05+09:00"
---

# Think while You Generate: Discrete Diffusion with Planned Denoising

## Abstract
Discrete diffusion has achieved state-of-the-art performance, outperforming or approaching autoregressive models on standard benchmarks. In this work, we introduce *Discrete Diffusion with Planned Denoising* (DDPD), a novel framework that separates the generation process into two models: a planner and a denoiser. At inference time, the planner selects which positions to denoise next by identifying the most corrupted positions in need of denoising, including both initially corrupted and those requiring additional refinement. This plan-and-denoise approach enables more efficient reconstruction during generation by iteratively identifying and denoising corruptions in the optimal order. DDPD outperforms traditional denoiser-only mask diffusion methods, achieving superior results on language modeling benchmarks such as *text8*, *OpenWebText*, and token-based generation on *ImageNet 256 × 256*. Notably, in language modeling, DDPD significantly reduces the performance gap between diffusion-based and autoregressive methods in terms of generative perplexity.  Code is available at [github.com/liusulin/DDPD](https://github.com/liusulin/DDPD).

## Metadata
- venue: ICLR
- year: 2025
- authors: Sulin Liu, Juno Nam, Andrew Campbell, Hannes Stark, Yilun Xu, Tommi Jaakkola, Rafael Gomez-Bombarelli
- arxiv_id: 
- openreview_id: MJNywBdSDy
- anthology_id: 
- pdf_url: https://openreview.net/pdf/80ba8dee1a9d549d30d6ce7019e5988875116829.pdf
- published: 2025
- keywords: discrete diffusion, generative models
