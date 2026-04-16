---
title: "Loopholing Discrete Diffusion: Deterministic Bypass of the Sampling Wall"
authors: ["Mingyu Jo", "Jaesik Yoon", "Justin Deschenaux", "Caglar Gulcehre", "Sungjin Ahn"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "wM3Mdk2Pa5"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7a7a0d5a52af5d39ad422eae9de6100301c7786e.pdf"
published: "2026"
categories: []
keywords: ["Discrete Diffusion", "Generative Models", "Deterministic Latent Pathway", "Self-Conditioning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:48+09:00"
---

# Loopholing Discrete Diffusion: Deterministic Bypass of the Sampling Wall

## Abstract
Discrete diffusion models offer a promising alternative to autoregressive generation through parallel decoding, but they suffer from a sampling wall: once categorical sampling occurs, rich distributional information collapses into one-hot vectors and cannot be propagated across steps, forcing subsequent steps to operate with limited information. To mitigate this problem, we introduce Loopholing, a novel and simple mechanism that preserves this information via a deterministic latent pathway, leading to Loopholing Discrete Diffusion Models (LDDMs). Trained efficiently with a self-conditioning strategy that avoids unrolling the full denoising trajectory, LDDMs achieve substantial gains—reducing generative perplexity by up to 61\% over prior baselines, thereby closing (and in some cases surpassing) the gap with autoregressive models, and producing more coherent text. Applied to reasoning tasks, LDDMs also improve performance on arithmetic benchmarks such as Countdown and Game of 24. These results also indicate that loopholing mitigates idle steps and oscillations, providing a general and effective path toward high-quality non-autoregressive text generation.

## Metadata
- venue: ICLR
- year: 2026
- authors: Mingyu Jo, Jaesik Yoon, Justin Deschenaux, Caglar Gulcehre, Sungjin Ahn
- arxiv_id: 
- openreview_id: wM3Mdk2Pa5
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7a7a0d5a52af5d39ad422eae9de6100301c7786e.pdf
- published: 2026
- keywords: Discrete Diffusion, Generative Models, Deterministic Latent Pathway, Self-Conditioning
