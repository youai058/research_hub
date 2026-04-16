---
title: "Derivative-Free Guidance in Continuous and Discrete Diffusion Models with Soft Value-based Decoding"
authors: ["Xiner Li", "Yulai Zhao", "Chenyu Wang", "Gabriele Scalia", "Gökcen Eraslan", "Surag Nair", "Tommaso Biancalani", "Shuiwang Ji", "Aviv Regev", "Sergey Levine", "Masatoshi Uehara"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "6QbbaEGkO7"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/2266f99491204cab176705627e07b1f3c4ba5cd4.pdf"
published: "2025"
categories: []
keywords: ["Biomolecular design", "Reward-guided generation", "Diffusion models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:15+09:00"
---

# Derivative-Free Guidance in Continuous and Discrete Diffusion Models with Soft Value-based Decoding

## Abstract
Diffusion models excel at capturing the natural design spaces of images, molecules, DNA, RNA, and protein sequences. However, rather than merely generating designs that are natural, we often aim to optimize downstream reward functions while preserving the naturalness of these design spaces. Existing methods for achieving this goal often require differentiable proxy models (e.g., classifier guidance or DPS) or involve computationally expensive fine-tuning of diffusion models (e.g., classifier-free guidance, RL-based fine-tuning). In our work, we propose a new method to address these challenges. Our algorithm is an iterative sampling method that integrates soft value functions, which looks ahead to how intermediate noisy states lead to high rewards in the future, into the standard inference procedure of pre-trained diffusion models. Notably, our approach avoids fine-tuning generative models and eliminates the need to construct differentiable models. This enables us to (1) directly utilize non-differentiable features/reward feedback, commonly used in many scientific domains, and (2) apply our method to recent discrete diffusion models in a principled way. Finally, we demonstrate the effectiveness of our algorithm across several domains, including image generation, molecule generation, and DNA/RNA sequence generation.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Xiner Li, Yulai Zhao, Chenyu Wang, Gabriele Scalia, Gökcen Eraslan, Surag Nair, Tommaso Biancalani, Shuiwang Ji, Aviv Regev, Sergey Levine, Masatoshi Uehara
- arxiv_id: 
- openreview_id: 6QbbaEGkO7
- anthology_id: 
- pdf_url: https://openreview.net/pdf/2266f99491204cab176705627e07b1f3c4ba5cd4.pdf
- published: 2025
- keywords: Biomolecular design, Reward-guided generation, Diffusion models
