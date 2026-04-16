---
title: "Effective and Efficient Masked Image Generation Models"
authors: ["Zebin You", "Jingyang Ou", "Xiaolu Zhang", "Jun Hu", "JUN ZHOU", "Chongxuan Li"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "pSnBPLYOBZ"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/978a4e4061043a1fa1f56eaa9dd8a858bcda5b3a.pdf"
published: "2025"
categories: []
keywords: ["masked diffusion model", "mask image modeling", "generative model", "efficient", "effective"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:24+09:00"
---

# Effective and Efficient Masked Image Generation Models

## Abstract
Although masked image generation models and masked diffusion models are designed with different motivations and objectives, we observe that they can be unified within a single framework. Building upon this insight, we carefully explore the design space of training and sampling, identifying key factors that contribute to both performance and efficiency. Based on the improvements observed during this exploration, we develop our model, referred to as \textbf{eMIGM}. Empirically, eMIGM demonstrates strong performance on ImageNet generation, as measured by Fréchet Inception Distance (FID). In particular, on ImageNet $256\times256$, with similar number of function evaluations (NFEs) and model parameters, eMIGM outperforms the seminal VAR. Moreover, as NFE and model parameters increase, eMIGM achieves performance comparable to the state-of-the-art continuous diffusion model REPA while requiring less than 45\% of the NFE. Additionally, on ImageNet $512\times512$, eMIGM outperforms the strong continuous diffusion model EDM2. Code is available at \url{https://github.com/ML-GSAI/eMIGM}.

## Metadata
- venue: ICML
- year: 2025
- authors: Zebin You, Jingyang Ou, Xiaolu Zhang, Jun Hu, JUN ZHOU, Chongxuan Li
- arxiv_id: 
- openreview_id: pSnBPLYOBZ
- anthology_id: 
- pdf_url: https://openreview.net/pdf/978a4e4061043a1fa1f56eaa9dd8a858bcda5b3a.pdf
- published: 2025
- keywords: masked diffusion model, mask image modeling, generative model, efficient, effective
