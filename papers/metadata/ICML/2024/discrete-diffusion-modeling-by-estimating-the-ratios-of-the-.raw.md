---
title: "Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution"
authors: ["Aaron Lou", "Chenlin Meng", "Stefano Ermon"]
venue: "ICML"
year: 2024
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "CNicRIVIPA"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f379d33db682a64ed4f3170540a0be077c82c7bf.pdf"
published: "2024"
categories: []
keywords: []
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:35+09:00"
---

# Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution

## Abstract
Despite their groundbreaking performance for many generative modeling tasks, diffusion models have fallen short on discrete data domains such as natural language. Crucially, standard diffusion models rely on the well-established theory of score matching, but efforts to generalize this to discrete structures have not yielded the same empirical gains. In this work, we bridge this gap by proposing score entropy, a novel loss that naturally extends score matching to discrete spaces, integrates seamlessly to build discrete diffusion models, and significantly boosts performance. Experimentally, we test our Score Entropy Discrete Diffusion models (SEDD) on standard language modeling tasks. For comparable model sizes, SEDD beats existing language diffusion paradigms (reducing perplexity by $25$-$75$%) and is competitive with autoregressive models, in particular outperforming GPT-2. Furthermore, compared to autoregressive mdoels, SEDD generates faithful text without requiring distribution annealing techniques like temperature scaling (around $6$-$8\times$ better generative perplexity than un-annealed GPT-2), can trade compute and quality (similar quality with $32\times$ fewer network evaluations), and enables controllable infilling (matching nucleus sampling quality while enabling other strategies besides left to right prompting).

## Metadata
- venue: ICML
- year: 2024
- authors: Aaron Lou, Chenlin Meng, Stefano Ermon
- arxiv_id: 
- openreview_id: CNicRIVIPA
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f379d33db682a64ed4f3170540a0be077c82c7bf.pdf
- published: 2024
