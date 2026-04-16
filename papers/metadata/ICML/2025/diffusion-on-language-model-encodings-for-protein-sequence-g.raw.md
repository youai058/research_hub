---
title: "Diffusion on Language Model Encodings for Protein Sequence Generation"
authors: ["Viacheslav Meshchaninov", "Pavel Strashnov", "Andrey Shevtsov", "Fedor Nikolaev", "Nikita Ivanisenko", "Olga Kardymon", "Dmitry Vetrov"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "xB9eROwBCB"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/247bdc9c2a584f53f7defdfab8bd5e01da3316bc.pdf"
published: "2025"
categories: []
keywords: ["continuous diffusion", "generative protein design", "score matching", "denoising models", "sequence modeling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:23+09:00"
---

# Diffusion on Language Model Encodings for Protein Sequence Generation

## Abstract
Protein *sequence* design has seen significant advances through discrete diffusion and autoregressive approaches, yet the potential of continuous diffusion remains underexplored. Here, we present *DiMA*, a latent diffusion framework that operates on protein language model representations. Through systematic exploration of architectural choices and diffusion components, we develop a robust methodology that generalizes across multiple protein encoders ranging from 8M to 3B parameters. We demonstrate that our framework achieves consistently high performance across sequence-only (ESM-2, ESMc), dual-decodable (CHEAP), and multimodal (SaProt) representations using the same architecture and training approach. We conduct extensive evaluation of existing methods alongside *DiMA* using multiple metrics across two protein modalities, covering quality, diversity, novelty, and distribution matching of generated proteins. *DiMA* consistently produces novel, high-quality and diverse protein sequences and achieves strong results compared to baselines such as autoregressive, discrete diffusion and flow matching language models. The model demonstrates versatile functionality, supporting conditional generation tasks including protein family-generation, motif scaffolding and infilling, and fold-specific sequence design, despite being trained solely on sequence data. This work provides a universal continuous diffusion framework for protein sequence generation, offering both architectural insights and practical applicability across various protein design scenarios.  Code is released at [GitHub](https://github.com/MeshchaninovViacheslav/DiMA).

## Metadata
- venue: ICML
- year: 2025
- authors: Viacheslav Meshchaninov, Pavel Strashnov, Andrey Shevtsov, Fedor Nikolaev, Nikita Ivanisenko, Olga Kardymon, Dmitry Vetrov
- arxiv_id: 
- openreview_id: xB9eROwBCB
- anthology_id: 
- pdf_url: https://openreview.net/pdf/247bdc9c2a584f53f7defdfab8bd5e01da3316bc.pdf
- published: 2025
- keywords: continuous diffusion, generative protein design, score matching, denoising models, sequence modeling
