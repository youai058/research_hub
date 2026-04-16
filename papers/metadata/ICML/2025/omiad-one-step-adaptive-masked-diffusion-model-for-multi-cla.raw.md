---
title: "OmiAD: One-Step Adaptive Masked Diffusion Model for Multi-class Anomaly Detection via Adversarial Distillation"
authors: ["Yaoxuan Feng", "Wenchao Chen", "Yuxin Li", "Bo Chen", "Yubiao Wang", "Zixuan Zhao", "Hongwei Liu", "Mingyuan Zhou"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "859NdHQv0Z"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/50dd4879498d5a3b9dcb4f17606c81e99e243e89.pdf"
published: "2025"
categories: []
keywords: ["Anomaly Detection", "Diffusion Model", "Diffusion Distillation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:23+09:00"
---

# OmiAD: One-Step Adaptive Masked Diffusion Model for Multi-class Anomaly Detection via Adversarial Distillation

## Abstract
Diffusion models have demonstrated outstanding performance in industrial anomaly detection. However, their iterative denoising nature results in slow inference speed, limiting their practicality for real-time industrial deployment. To address this challenge, we propose OmiAD, a one-step masked diffusion model for multi-class anomaly detection, derived from a well-designed multi-step  **A**daptive  **M**asked  **D**iffusion  **M**odel (AMDM) and compressed using  **A**dversarial  **S**core  **D**istillation (ASD). OmiAD first introduces AMDM, equipped with an adaptive masking strategy that dynamically adjusts masking patterns based on noise levels and encourages the model to reconstruct anomalies as normal counterparts by leveraging broader context, to reduce the pixel-level shortcut reliance. Then, ASD  is developed to compress the multi-step diffusion process into a single-step generator by score distillation and incorporating a shared-weight discriminator effectively reusing parameters while significantly improving both inference efficiency and detection performance. The effectiveness of OmiAD is validated on four diverse datasets, achieving state-of-the-art performance across seven metrics while delivering a remarkable inference speedup.

## Metadata
- venue: ICML
- year: 2025
- authors: Yaoxuan Feng, Wenchao Chen, Yuxin Li, Bo Chen, Yubiao Wang, Zixuan Zhao, Hongwei Liu, Mingyuan Zhou
- arxiv_id: 
- openreview_id: 859NdHQv0Z
- anthology_id: 
- pdf_url: https://openreview.net/pdf/50dd4879498d5a3b9dcb4f17606c81e99e243e89.pdf
- published: 2025
- keywords: Anomaly Detection, Diffusion Model, Diffusion Distillation
