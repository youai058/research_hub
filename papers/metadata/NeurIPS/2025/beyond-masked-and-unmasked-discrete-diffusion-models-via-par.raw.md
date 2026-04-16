---
title: "Beyond Masked and Unmasked: Discrete Diffusion Models via Partial Masking"
authors: ["Chen-Hao Chao", "Wei-Fang Sun", "Hanwen Liang", "Chun-Yi Lee", "Rahul Krishnan"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "nqpbbvEZwF"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/378f9eb0aa7d3888d02283257a36c36a0f7d6e38.pdf"
published: "2025"
categories: []
keywords: ["Discrete Diffusion Models", "Masked Diffusion Models", "Generative Models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:21+09:00"
---

# Beyond Masked and Unmasked: Discrete Diffusion Models via Partial Masking

## Abstract
Masked diffusion models (MDM) are powerful generative models for discrete data that generate samples by progressively unmasking tokens in a sequence. Each token can take one of two states: masked or unmasked. We observe that token sequences often remain unchanged between consecutive sampling steps; consequently, the model repeatedly processes identical inputs, leading to redundant computation. To address this inefficiency, we propose the Partial masking scheme (Prime), which augments MDM by allowing tokens to take intermediate states interpolated between the masked and unmasked states. This design enables the model to make predictions based on partially observed token information, and facilitates a fine-grained denoising process. We derive a variational training objective and introduce a simple architectural design to accommodate intermediate-state inputs. Our method demonstrates superior performance across a diverse set of generative modeling tasks. On text data, it achieves a perplexity of 15.36 on OpenWebText, outperforming previous MDM (21.52), autoregressive models (17.54), and their hybrid variants (17.58), without relying on an autoregressive formulation. On image data, it attains competitive FID scores of 3.26 on CIFAR-10 and 6.98 on ImageNet-32, comparable to leading continuous generative models.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Chen-Hao Chao, Wei-Fang Sun, Hanwen Liang, Chun-Yi Lee, Rahul Krishnan
- arxiv_id: 
- openreview_id: nqpbbvEZwF
- anthology_id: 
- pdf_url: https://openreview.net/pdf/378f9eb0aa7d3888d02283257a36c36a0f7d6e38.pdf
- published: 2025
- keywords: Discrete Diffusion Models, Masked Diffusion Models, Generative Models
