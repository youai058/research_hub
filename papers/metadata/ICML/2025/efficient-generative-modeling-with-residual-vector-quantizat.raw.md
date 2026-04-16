---
title: "Efficient Generative Modeling with Residual Vector Quantization-Based Tokens"
authors: ["Jaehyeon Kim", "Taehong Moon", "Keon Lee", "Jaewoong Cho"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "f8uPzuMNDq"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e71ed8eb46d1d416eaab7b0e9824df8f01220cfd.pdf"
published: "2025"
categories: []
keywords: ["generative models", "discrete diffusion", "residual vector quantization", "transformer", "text-to-speech"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:26+09:00"
---

# Efficient Generative Modeling with Residual Vector Quantization-Based Tokens

## Abstract
We introduce ResGen, an efficient Residual Vector Quantization (RVQ)-based generative model for high-fidelity generation with fast sampling. RVQ improves data fidelity by increasing the number of quantization steps, referred to as depth, but deeper quantization typically increases inference steps in generative models. To address this, ResGen directly predicts the vector embedding of collective tokens rather than individual ones, ensuring that inference steps remain independent of RVQ depth. Additionally, we formulate token masking and multi-token prediction within a probabilistic framework using discrete diffusion and variational inference. We validate the efficacy and generalizability of the proposed method on two challenging tasks across different modalities: conditional image generation on ImageNet 256×256 and zero-shot text-to-speech synthesis. Experimental results demonstrate that ResGen outperforms autoregressive counterparts in both tasks, delivering superior performance without compromising sampling speed. Furthermore, as we scale the depth of RVQ, our generative models exhibit enhanced generation fidelity or faster sampling speeds compared to similarly sized baseline models.

## Metadata
- venue: ICML
- year: 2025
- authors: Jaehyeon Kim, Taehong Moon, Keon Lee, Jaewoong Cho
- arxiv_id: 
- openreview_id: f8uPzuMNDq
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e71ed8eb46d1d416eaab7b0e9824df8f01220cfd.pdf
- published: 2025
- keywords: generative models, discrete diffusion, residual vector quantization, transformer, text-to-speech
