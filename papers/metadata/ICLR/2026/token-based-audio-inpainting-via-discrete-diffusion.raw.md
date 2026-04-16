---
title: "Token-Based Audio Inpainting via Discrete Diffusion"
authors: ["Tali Dror", "Iftach Shoham", "Moshe Buchris", "Oren Gal", "Haim H. Permuter", "Gilad Katz", "Eliya Nachmani"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "9ZogqiyWXm"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/2eaa583c118ed6d4501ee5a8a004e4baab30f54d.pdf"
published: "2026"
categories: []
keywords: ["Audio inpainting", "Discrete diffusion models", "Transformer-based diffusion", "Audio tokenization", "Generative modeling", "Music restoration"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:55+09:00"
---

# Token-Based Audio Inpainting via Discrete Diffusion

## Abstract
Audio inpainting seeks to restore missing segments in degraded recordings. Previous diffusion-based methods exhibit impaired performance when the missing region is large. We introduce the first approach that applies discrete diffusion over tokenized music representations from a pre-trained audio tokenizer, enabling stable and semantically coherent restoration of long gaps. Our method further incorporates two training approaches: a derivative-based regularization loss that enforces smooth temporal dynamics, and a span-based absorbing transition that provides structured corruption during diffusion. Experiments on the MusicNet
and MAESTRO datasets with gaps up to 750ms show that our approach consistently outperforms strong baselines across range of gap lengths, for gaps of 150ms and above. This work advances musical audio restoration and introduces new directions for discrete diffusion model training. Visit our project page for examples and code.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tali Dror, Iftach Shoham, Moshe Buchris, Oren Gal, Haim H. Permuter, Gilad Katz, Eliya Nachmani
- arxiv_id: 
- openreview_id: 9ZogqiyWXm
- anthology_id: 
- pdf_url: https://openreview.net/pdf/2eaa583c118ed6d4501ee5a8a004e4baab30f54d.pdf
- published: 2026
- keywords: Audio inpainting, Discrete diffusion models, Transformer-based diffusion, Audio tokenization, Generative modeling, Music restoration
