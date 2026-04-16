---
title: "$\\text{Di}^2\\text{Pose}$: Discrete Diffusion Model for Occluded 3D Human Pose Estimation"
authors: ["Weiquan Wang", "Jun Xiao", "Chunping Wang", "Wei Liu", "Zhao Wang", "Long Chen"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "p2PO2PUPFY"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/2f464387bc4d5c53f929c419cd4f83dc55f1e5a3.pdf"
published: "2024"
categories: []
keywords: ["Occluded 3D human pose estimation; Discrete diffusion model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:33+09:00"
---

# $\text{Di}^2\text{Pose}$: Discrete Diffusion Model for Occluded 3D Human Pose Estimation

## Abstract
Diffusion models have demonstrated their effectiveness in addressing the inherent uncertainty and indeterminacy in monocular 3D human pose estimation (HPE). 
Despite their strengths, the need for large search spaces and the corresponding demand for substantial training data make these models prone to generating biomechanically unrealistic poses. 
This challenge is particularly noticeable in occlusion scenarios, where the complexity of inferring 3D structures from 2D images intensifies. 
In response to these limitations, we introduce the **Di**screte **Di**ffusion **Pose** (**$\text{Di}^2\text{Pose}$**), a novel framework designed for occluded 3D HPE that capitalizes on the benefits of a discrete diffusion model. 
Specifically, **$\text{Di}^2\text{Pose}$** employs a two-stage process: it first converts 3D poses into a discrete representation through a pose quantization step, which is subsequently modeled in latent space through a discrete diffusion process. 
This methodological innovation restrictively confines the search space towards physically viable configurations and enhances the model’s capability to comprehend how occlusions affect human pose within the latent space. 
Extensive evaluations conducted on various benchmarks (e.g., Human3.6M, 3DPW, and 3DPW-Occ) have demonstrated its effectiveness.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Weiquan Wang, Jun Xiao, Chunping Wang, Wei Liu, Zhao Wang, Long Chen
- arxiv_id: 
- openreview_id: p2PO2PUPFY
- anthology_id: 
- pdf_url: https://openreview.net/pdf/2f464387bc4d5c53f929c419cd4f83dc55f1e5a3.pdf
- published: 2024
- keywords: Occluded 3D human pose estimation; Discrete diffusion model
