---
title: "RNE: plug-and-play diffusion inference-time control and energy-based training"
authors: ["Jiajun He", "José Miguel Hernández-Lobato", "Yuanqi Du", "Francisco Vargas"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "fkf7tlkN8q"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/fcbb333520b03261ac1786dde85cf3cb3671ece0.pdf"
published: "2026"
categories: []
keywords: ["diffusion generative models", "SDE", "SMC", "sequential monte carlo"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:58+09:00"
---

# RNE: plug-and-play diffusion inference-time control and energy-based training

## Abstract
Diffusion models generate data by removing noise gradually, which corresponds to the time-reversal of a noising process.
However, access to only the denoising kernels is often insufficient.
In many applications, we need the knowledge of the marginal densities along the generation trajectory, which enables tasks such as inference-time control.
To address this gap, in this paper, we introduce the Radon-Nikodym Estimator (RNE).
Based on the concept of the density ratio between path distributions, it reveals a fundamental connection between marginal densities and transition kernels, providing a flexible plug-and-play framework that unifies (1) diffusion density estimation, (2) inference-time control, and (3) energy-based diffusion training under a single perspective.
Experiments demonstrated that RNE delivers strong results in inference-time control applications, such as annealing and model composition, with promising inference-time scaling performance, and achieves simple yet efficient regularisation for training energy-based diffusion models.
Additionally, our proposed RNE is modality-agnostic and applicable not only to continuous diffusion models but also to their discrete diffusion counterparts.

## Metadata
- venue: ICLR
- year: 2026
- authors: Jiajun He, José Miguel Hernández-Lobato, Yuanqi Du, Francisco Vargas
- arxiv_id: 
- openreview_id: fkf7tlkN8q
- anthology_id: 
- pdf_url: https://openreview.net/pdf/fcbb333520b03261ac1786dde85cf3cb3671ece0.pdf
- published: 2026
- keywords: diffusion generative models, SDE, SMC, sequential monte carlo
