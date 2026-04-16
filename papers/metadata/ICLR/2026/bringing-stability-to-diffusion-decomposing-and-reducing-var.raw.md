---
title: "Bringing Stability to Diffusion: Decomposing and Reducing Variance of Training Masked Diffusion Models"
authors: ["Mengni Jia", "Mengyu Zhou", "Yihao Liu", "xiaoxi jiang", "guanjunjiang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "IobTEbQ3vt"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/23b37f679dee02bf9a8237afa986b53455836d5d.pdf"
published: "2026"
categories: []
keywords: ["Diffusion LLMs", "Masked Diffusion Models", "Training Variance", "Training Stability", "Mask Schedule", "Mask Sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:52+09:00"
---

# Bringing Stability to Diffusion: Decomposing and Reducing Variance of Training Masked Diffusion Models

## Abstract
Masked diffusion models (MDMs) are a promising alternative to autoregressive models (ARMs), but they suffer from **inherently** much higher training variance. High variance leads to noisier gradient estimates and unstable optimization, so even equally strong pretrained MDMs and ARMs that are competitive at initialization often diverge after task-specific training, with MDMs falling far behind. Currently, there has been no theoretical explanation or systematic solution. In this paper, we derive **the first decomposition** of MDM training variance into three sources: {A} masking pattern noise, {B} masking rate noise, and {C} data noise -- while ARMs are only affected by {C}. This cleanly explains the fundamental training gap. Building on this foundation, we design six variance-reduction methods, including two core methods: (1) P-POTS, a **Pareto-optimal** $t$-sampler that minimizes training variance by sampling harder $t$ values more often with appropriately smaller update steps, and (2) MIRROR, which uses negatively correlated samples to reduce {A}. Experiments show that, compared to standard MDM training, our methods improve accuracy by **7–8\%** on complex reasoning tasks, while simultaneously reducing run-to-run variability to **near ARM levels**, substantially narrowing the gap with strong ARM baselines; in most settings, even the best baseline method runs remain below the worst run of our method.

## Metadata
- venue: ICLR
- year: 2026
- authors: Mengni Jia, Mengyu Zhou, Yihao Liu, xiaoxi jiang, guanjunjiang
- arxiv_id: 
- openreview_id: IobTEbQ3vt
- anthology_id: 
- pdf_url: https://openreview.net/pdf/23b37f679dee02bf9a8237afa986b53455836d5d.pdf
- published: 2026
- keywords: Diffusion LLMs, Masked Diffusion Models, Training Variance, Training Stability, Mask Schedule, Mask Sampling
