---
title: "Inference-Time Scaling of Discrete Diffusion Models via Importance Weighting and Optimal Proposal Design"
authors: ["Zijing Ou", "Chinmay Pani", "Yingzhen Li"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "7wbrFQvfdH"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/1c09e8910b87fe91f9a7daf54c81be7fe1952b0d.pdf"
published: "2026"
categories: []
keywords: ["discrete diffusion", "test-time scaling", "reward aligntment"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:50+09:00"
---

# Inference-Time Scaling of Discrete Diffusion Models via Importance Weighting and Optimal Proposal Design

## Abstract
Discrete diffusion models have become highly effective across various domains. However, real-world applications often require the generative process to adhere to certain constraints.
To this end, we propose a Sequential Monte Carlo (SMC) framework that enables scalable inference-time control of discrete diffusion models through principled importance weighting and optimal proposal construction.
Specifically, our approach derives tractable importance weights for a range of intermediate targets and characterises the optimal proposal, for which we develop two practical approximations: a first-order gradient-based approximation and an amortised proposal trained to minimise the log-variance of the importance weights.
Empirical results across synthetic tasks, language modelling, biology design, and text-to-image generation demonstrate that our framework enhances controllability and sample quality, highlighting the effectiveness of SMC as a versatile recipe for scaling discrete diffusion models at inference time.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zijing Ou, Chinmay Pani, Yingzhen Li
- arxiv_id: 
- openreview_id: 7wbrFQvfdH
- anthology_id: 
- pdf_url: https://openreview.net/pdf/1c09e8910b87fe91f9a7daf54c81be7fe1952b0d.pdf
- published: 2026
- keywords: discrete diffusion, test-time scaling, reward aligntment
