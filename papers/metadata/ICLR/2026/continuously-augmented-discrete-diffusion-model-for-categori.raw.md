---
title: "Continuously Augmented Discrete Diffusion model for Categorical Generative Modeling"
authors: ["Huangjie Zheng", "Shansan Gong", "Ruixiang ZHANG", "Tianrong Chen", "Jiatao Gu", "Mingyuan Zhou", "Navdeep Jaitly", "Yizhe Zhang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "JNAZ3e7Bwt"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/9d9850784a1a0f31dbd52d73ca4ec957e88319fb.pdf"
published: "2026"
categories: []
keywords: ["Diffusion", "Language Modeling", "Code generation", "Image generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:50+09:00"
---

# Continuously Augmented Discrete Diffusion model for Categorical Generative Modeling

## Abstract
Standard discrete diffusion models treat all unobserved states the same way, typically mapping them to an absorbing [MASK] token. This creates an "information void" where global semantic information that may be inferred for the masked tokens from the unmasked tokens is not directly passed from one denoising step to another.  We introduce **Continuously Augmented Discrete Diffusion (CADD)**, a framework that augments the discrete state space with a paired diffusion in a continuous latent space. This yields graded, gradually corrupted states in which masked tokens are represented by noisy yet informative latent vectors rather than information voids. At each reverse step, CADD uses the continuous latent as a semantic hint to guide discrete denoising. The design is clean and compatible with existing discrete diffusion training. At sampling time, the strength and estimator of the continuous latent vector enables a controlled trade-off between mode-coverage (diversity-oriented) and mode-seeking (context-localization-oriented). Empirically, we demonstrate CADD improves generative quality over mask-based diffusion across text generation, image synthesis, and code modeling, with consistent gains on both qualitative and quantitative metrics against strong discrete baselines.

## Metadata
- venue: ICLR
- year: 2026
- authors: Huangjie Zheng, Shansan Gong, Ruixiang ZHANG, Tianrong Chen, Jiatao Gu, Mingyuan Zhou, Navdeep Jaitly, Yizhe Zhang
- arxiv_id: 
- openreview_id: JNAZ3e7Bwt
- anthology_id: 
- pdf_url: https://openreview.net/pdf/9d9850784a1a0f31dbd52d73ca4ec957e88319fb.pdf
- published: 2026
- keywords: Diffusion, Language Modeling, Code generation, Image generation
