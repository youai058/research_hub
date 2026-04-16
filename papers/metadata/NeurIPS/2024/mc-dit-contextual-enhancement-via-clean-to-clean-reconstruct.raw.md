---
title: "MC-DiT: Contextual Enhancement via Clean-to-Clean Reconstruction for Masked Diffusion Models"
authors: ["Guanghao Zheng", "Yuchen Liu", "Wenrui Dai", "Chenglin Li", "Junni Zou", "Hongkai Xiong"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "y9sHKrdnRt"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/44798d431529adc7582ec95a03e0b069dec11d02.pdf"
published: "2024"
categories: []
keywords: ["Diffusion", "Transformer", "Masked Autoencoder"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:33+09:00"
---

# MC-DiT: Contextual Enhancement via Clean-to-Clean Reconstruction for Masked Diffusion Models

## Abstract
Diffusion Transformer (DiT) is emerging as a cutting-edge trend in the landscape of generative diffusion models for image generation. Recently, masked-reconstruction strategies have been considered to improve the efficiency and semantic consistency in training DiT but suffer from deficiency in contextual information extraction. In this paper, we provide a new insight to reveal that noisy-to-noisy masked-reconstruction harms sufficient utilization of contextual information. We further demonstrate the insight with theoretical analysis and empirical study on the mutual information between unmasked and masked patches. Guided by such insight, we propose a novel training paradigm named MC-DiT for fully learning contextual information via diffusion denoising at different noise variances with clean-to-clean mask-reconstruction. Moreover, to avoid model collapse, we design two complementary branches of DiT decoders for enhancing the use of noisy patches and mitigating excessive reliance on clean patches in reconstruction. Extensive experimental results on 256$\times$256 and 512$\times$512 image generation on the ImageNet dataset demonstrate that the proposed MC-DiT achieves state-of-the-art performance in unconditional and conditional image generation with enhanced convergence speed.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Guanghao Zheng, Yuchen Liu, Wenrui Dai, Chenglin Li, Junni Zou, Hongkai Xiong
- arxiv_id: 
- openreview_id: y9sHKrdnRt
- anthology_id: 
- pdf_url: https://openreview.net/pdf/44798d431529adc7582ec95a03e0b069dec11d02.pdf
- published: 2024
- keywords: Diffusion, Transformer, Masked Autoencoder
