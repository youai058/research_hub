---
title: "Encoder-Decoder Diffusion Language Models for Efficient Training and Inference"
authors: ["Marianne Arriola", "Yair Schiff", "Hao Phung", "Aaron Gokaslan", "Volodymyr Kuleshov"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "5jneOToPou"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/3d753fd65082c632fc592f9aeba5b84e35fb1823.pdf"
published: "2025"
categories: []
keywords: ["Text Diffusion", "Diffusion Models", "Language Models", "Generative Models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:14+09:00"
---

# Encoder-Decoder Diffusion Language Models for Efficient Training and Inference

## Abstract
Discrete diffusion models enable parallel token sampling for faster inference than autoregressive approaches. However, prior diffusion models use a decoder-only architecture, which requires sampling algorithms that invoke the full network at every denoising step and incur high computational cost. Our key insight is that discrete diffusion models perform two types of computation: 1) representing clean tokens and 2) denoising corrupted tokens, which enables us to use separate modules for each task. We propose an encoder-decoder architecture to accelerate discrete diffusion inference, which relies on an encoder to represent clean tokens and a lightweight decoder to iteratively refine a noised sequence. We also show that this architecture enables faster training of block diffusion models, which partition sequences into blocks for better quality and are commonly used in diffusion language model inference. We introduce a framework for **E**fficient **E**ncoder-**D**ecoder **D**iffusion (E2D2), consisting of an architecture with specialized training and sampling algorithms, and we show that E2D2 achieves superior trade-offs between generation quality and inference throughput on summarization, translation, and mathematical reasoning tasks.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Marianne Arriola, Yair Schiff, Hao Phung, Aaron Gokaslan, Volodymyr Kuleshov
- arxiv_id: 
- openreview_id: 5jneOToPou
- anthology_id: 
- pdf_url: https://openreview.net/pdf/3d753fd65082c632fc592f9aeba5b84e35fb1823.pdf
- published: 2025
- keywords: Text Diffusion, Diffusion Models, Language Models, Generative Models
