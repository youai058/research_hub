---
title: "SketchDNN: Joint Continuous-Discrete Diffusion for CAD Sketch Generation"
authors: ["Sathvik Reddy Chereddy", "John Femiani"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "CxnKXLDCZM"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/86192b054292aff3ad1c843a747db38993e88a8e.pdf"
published: "2025"
categories: []
keywords: ["Diffusion", "Discrete Diffusion", "CAD", "CAD Sketch", "Generative", "AI", "ML", "Gaussian-Softmax"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:24+09:00"
---

# SketchDNN: Joint Continuous-Discrete Diffusion for CAD Sketch Generation

## Abstract
We present SketchDNN, a generative model for synthesizing CAD sketches that jointly models both continuous parameters and discrete class labels through a unified continuous-discrete diffusion process. Our core innovation is Gaussian-Softmax diffusion, where logits perturbed with Gaussian noise are projected onto the probability simplex via a softmax transformation, facilitating blended class labels for discrete variables. This formulation addresses 2 key challenges, namely, the heterogeneity of primitive parameterizations and the permutation invariance of primitives in CAD sketches. Our approach significantly improves generation quality, reducing Fréchet Inception Distance (FID) from 16.04 to 7.80 and negative log-likelihood (NLL) from 84.8 to 81.33, establishing a new state-of-the-art in CAD sketch generation on the SketchGraphs dataset.

## Metadata
- venue: ICML
- year: 2025
- authors: Sathvik Reddy Chereddy, John Femiani
- arxiv_id: 
- openreview_id: CxnKXLDCZM
- anthology_id: 
- pdf_url: https://openreview.net/pdf/86192b054292aff3ad1c843a747db38993e88a8e.pdf
- published: 2025
- keywords: Diffusion, Discrete Diffusion, CAD, CAD Sketch, Generative, AI, ML, Gaussian-Softmax
