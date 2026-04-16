---
title: "Towards Aligned Layout Generation via Diffusion Model with Aesthetic Constraints"
authors: ["Jian Chen", "Ruiyi Zhang", "Yufan Zhou", "Changyou Chen"]
venue: "ICLR"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "kJ0qp9Xdsh"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/04e7806219285a0540cd51b589eb2928e15aac57.pdf"
published: "2024"
categories: []
keywords: ["Diffusion model", "Layout generation", "Constrained Optimization"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:30+09:00"
---

# Towards Aligned Layout Generation via Diffusion Model with Aesthetic Constraints

## Abstract
Controllable layout generation refers to the process of creating a plausible visual arrangement of elements within a graphic design (*e.g.*, document and web designs) with constraints representing design intentions. Although recent diffusion-based models have achieved state-of-the-art FID scores, they tend to exhibit more pronounced misalignment compared to earlier transformer-based models. In this work, we propose the **LA**yout **C**onstraint diffusion mod**E**l (LACE), a unified model to handle a broad range of layout generation tasks, such as arranging elements with specified attributes and refining or completing a coarse layout design. The model is based on continuous diffusion models. Compared with existing methods that use discrete diffusion models, continuous state-space design can enable the incorporation of continuous aesthetic constraint functions in training more naturally. For conditional generation, we propose injecting layout conditions in the form of masks or gradient guidance during inference. Empirical results show that LACE produces high-quality layouts and outperforms existing state-of-the-art baselines. We will release our source code and model checkpoints.

## Metadata
- venue: ICLR
- year: 2024
- authors: Jian Chen, Ruiyi Zhang, Yufan Zhou, Changyou Chen
- arxiv_id: 
- openreview_id: kJ0qp9Xdsh
- anthology_id: 
- pdf_url: https://openreview.net/pdf/04e7806219285a0540cd51b589eb2928e15aac57.pdf
- published: 2024
- keywords: Diffusion model, Layout generation, Constrained Optimization
