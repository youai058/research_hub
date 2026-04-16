---
title: "Generalized Interpolating Discrete Diffusion"
authors: ["Dimitri von Rütte", "Janis Fluri", "Yuhui Ding", "Antonio Orvieto", "Bernhard Schölkopf", "Thomas Hofmann"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "rvZv7sDPV9"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/758f25e6a732288e720b11f4e2122e8f74ab3e5a.pdf"
published: "2025"
categories: []
keywords: ["diffusion models", "discrete diffusion", "language models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:25+09:00"
---

# Generalized Interpolating Discrete Diffusion

## Abstract
While state-of-the-art language models achieve impressive results through next-token prediction, they have inherent limitations such as the inability to revise already generated tokens. This has prompted exploration of alternative approaches such as discrete diffusion. However, masked diffusion, which has emerged as a popular choice due to its simplicity and effectiveness, reintroduces this inability to revise words. To overcome this, we generalize masked diffusion, deriving a new family of general interpolating discrete diffusion (GIDD) which offers greater flexibility in the design of the noising processes. Leveraging a novel diffusion ELBO, we achieve compute-matched state-of-the-art performance in diffusion language modeling. Exploiting GIDD's flexibility, we explore a hybrid approach combining masking and uniform noise, leading to improved sample quality and unlocking the ability for the model to correct its own mistakes, an area where autoregressive models notoriously have struggled.
Code: https://github.com/dvruette/gidd/

## Metadata
- venue: ICML
- year: 2025
- authors: Dimitri von Rütte, Janis Fluri, Yuhui Ding, Antonio Orvieto, Bernhard Schölkopf, Thomas Hofmann
- arxiv_id: 
- openreview_id: rvZv7sDPV9
- anthology_id: 
- pdf_url: https://openreview.net/pdf/758f25e6a732288e720b11f4e2122e8f74ab3e5a.pdf
- published: 2025
- keywords: diffusion models, discrete diffusion, language models
