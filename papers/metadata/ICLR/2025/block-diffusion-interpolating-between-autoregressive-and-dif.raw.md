---
title: "Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models"
authors: ["Marianne Arriola", "Aaron Gokaslan", "Justin T Chiu", "Zhihan Yang", "Zhixuan Qi", "Jiaqi Han", "Subham Sekhar Sahoo", "Volodymyr Kuleshov"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "tyEyYT267x"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/4e4363bc2a1f91eed00109d9aee07bf2c209afb1.pdf"
published: "2025"
categories: []
keywords: ["Diffusion Models", "Text Diffusion", "Generative Models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:04+09:00"
---

# Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models

## Abstract
Diffusion language models offer unique benefits over autoregressive models due to their potential for parallelized generation and controllability, yet they lag in likelihood modeling and are limited to fixed-length generation. In this work, we introduce a class of block diffusion language models that interpolate between discrete denoising diffusion and autoregressive models. Block diffusion overcomes key limitations of both approaches by supporting flexible-length generation and improving inference efficiency with KV caching and parallel token sampling. We propose a recipe for building effective block diffusion models that includes an efficient training algorithm, estimators of gradient variance, and data-driven noise schedules to minimize the variance. Block diffusion sets a new state-of-the-art performance among diffusion models on language modeling benchmarks and enables generation of arbitrary-length sequences. We provide the code, along with the model weights and blog post on the project page: https://m-arriola.com/bd3lms/

## Metadata
- venue: ICLR
- year: 2025
- authors: Marianne Arriola, Aaron Gokaslan, Justin T Chiu, Zhihan Yang, Zhixuan Qi, Jiaqi Han, Subham Sekhar Sahoo, Volodymyr Kuleshov
- arxiv_id: 
- openreview_id: tyEyYT267x
- anthology_id: 
- pdf_url: https://openreview.net/pdf/4e4363bc2a1f91eed00109d9aee07bf2c209afb1.pdf
- published: 2025
- keywords: Diffusion Models, Text Diffusion, Generative Models
