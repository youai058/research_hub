---
title: "Diffusion Beats Autoregressive in Data-Constrained Settings"
authors: ["Mihir Prabhudesai", "Mengning Wu", "Amir Zadeh", "Katerina Fragkiadaki", "Deepak Pathak"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "W5Ht05jF4c"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/1ef34bd9a9da38f85fb1499298290a5323378d49.pdf"
published: "2025"
categories: []
keywords: ["diffusion", "autoregressive", "data-constrainted", "generative modelling", "discrete diffusion", "diffusion llms"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:16+09:00"
---

# Diffusion Beats Autoregressive in Data-Constrained Settings

## Abstract
Autoregressive (AR) models have long dominated the landscape of large language models, driving progress across a wide range of tasks. Recently, diffusion-based language models have emerged as a promising alternative, though their advantages over AR models remain underexplored. In this paper, we systematically study masked diffusion models in data-constrained settings—where training involves repeated passes over limited data—and find that they significantly outperform AR models when compute is abundant but data is scarce. Diffusion models make better use of repeated data, achieving lower validation loss and superior downstream performance. We find new scaling laws for diffusion models and derive a closed-form expression for the critical compute threshold at which diffusion begins to outperform AR. Finally, we explain why diffusion models excel in this regime: their randomized masking objective implicitly trains over a rich distribution of token orderings, acting as an implicit data augmentation that AR’s fixed left-to-right factorization lacks. Our results suggest that when data, not compute, is the bottleneck, diffusion models offer a compelling alternative to the standard AR paradigm. Our code is available at: https://diffusion-scaling.github.io

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Mihir Prabhudesai, Mengning Wu, Amir Zadeh, Katerina Fragkiadaki, Deepak Pathak
- arxiv_id: 
- openreview_id: W5Ht05jF4c
- anthology_id: 
- pdf_url: https://openreview.net/pdf/1ef34bd9a9da38f85fb1499298290a5323378d49.pdf
- published: 2025
- keywords: diffusion, autoregressive, data-constrainted, generative modelling, discrete diffusion, diffusion llms
