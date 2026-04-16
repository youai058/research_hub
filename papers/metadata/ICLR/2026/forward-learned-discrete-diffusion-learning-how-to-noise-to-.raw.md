---
title: "Forward-Learned Discrete Diffusion: Learning how to noise to denoise faster"
authors: ["Grigory Bartosh", "Teodora Pandeva", "Sushrut Karmalkar", "Javier Zazo"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "45EtKUdgbJ"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/423cc9fc7aabbf437cedcd89493f10f4951df037.pdf"
published: "2026"
categories: []
keywords: ["diffusion", "generative models", "variational inference"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:46+09:00"
---

# Forward-Learned Discrete Diffusion: Learning how to noise to denoise faster

## Abstract
Discrete diffusion models are a powerful class of generative models that demonstrate strong performance across many domains. However, for efficiency, discrete diffusion typically parameterizes the generative (reverse) process with factorized distributions, which makes it difficult for the model to learn a target process in a small number of steps and necessitates a long, computationally expensive sampling procedure. To reduce the gap between the target and model distributions and enable few-step generation, we introduce a learnable noising (forward) process for discrete diffusion. Instead of fixing a Markovian forward chain, we adopt a non-Markovian formulation and introduce learnable marginal and posterior distributions. This allows the generative process to remain factorized while matching the target defined by the noising process. We train all parameters end-to-end under the standard variational objective.

## Metadata
- venue: ICLR
- year: 2026
- authors: Grigory Bartosh, Teodora Pandeva, Sushrut Karmalkar, Javier Zazo
- arxiv_id: 
- openreview_id: 45EtKUdgbJ
- anthology_id: 
- pdf_url: https://openreview.net/pdf/423cc9fc7aabbf437cedcd89493f10f4951df037.pdf
- published: 2026
- keywords: diffusion, generative models, variational inference
