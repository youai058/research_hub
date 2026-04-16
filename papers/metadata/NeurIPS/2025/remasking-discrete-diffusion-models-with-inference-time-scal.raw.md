---
title: "Remasking Discrete Diffusion Models with Inference-Time Scaling"
authors: ["Guanghan Wang", "Yair Schiff", "Subham Sekhar Sahoo", "Volodymyr Kuleshov"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "IJryQAOy0p"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/0c977a863006164f57b33a6e638f6d83d52bf588.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion", "diffusion language models", "diffusion models", "diffusion samplers", "probabilistic generative models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:15+09:00"
---

# Remasking Discrete Diffusion Models with Inference-Time Scaling

## Abstract
Part of the success of diffusion models stems from their ability to perform iterative refinement, i.e., repeatedly correcting outputs during generation. However, modern masked discrete diffusion lacks this capability: when a token is generated, it cannot be updated again, even when it introduces an error. Here, we address this limitation by introducing the remasking diffusion model (ReMDM) sampler, a method that can be applied to pretrained masked diffusion models in a principled way and that is derived from a discrete diffusion model with a custom remasking backward process. Most interestingly, ReMDM endows discrete diffusion with a form of inference-time compute scaling. By increasing the number of sampling steps, ReMDM generates natural language outputs that approach the quality of autoregressive models, whereas when the computation budget is limited, ReMDM better maintains quality. ReMDM also improves sample quality of masked diffusion models for discretized images, and in scientific domains such as molecule design, ReMDM facilitates diffusion guidance and pushes the Pareto frontier of controllability relative to classical masking and uniform noise diffusion. When applied to large pretrained diffusion language models, ReMDM boosts the model’s performance on downstream tasks requiring factual knowledge grasp and reasoning ability.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Guanghan Wang, Yair Schiff, Subham Sekhar Sahoo, Volodymyr Kuleshov
- arxiv_id: 
- openreview_id: IJryQAOy0p
- anthology_id: 
- pdf_url: https://openreview.net/pdf/0c977a863006164f57b33a6e638f6d83d52bf588.pdf
- published: 2025
- keywords: discrete diffusion, diffusion language models, diffusion models, diffusion samplers, probabilistic generative models
