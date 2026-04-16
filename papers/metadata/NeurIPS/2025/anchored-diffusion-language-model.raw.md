---
title: "Anchored Diffusion Language Model"
authors: ["Litu Rout", "Constantine Caramanis", "Sanjay Shakkottai"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "E8adS5srds"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/3382d1c97cabea9ba146422066b3f69a4a2fd5f3.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion", "diffusion language models", "large-language models", "generative modeling", "planning", "reasoning", "chain-of-thought"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:20+09:00"
---

# Anchored Diffusion Language Model

## Abstract
Diffusion Language Models (DLMs) promise parallel generation and bidirectional context, yet they underperform autoregressive (AR) models in both *likelihood modeling* and *generated text quality*. We identify that this performance gap arises when important tokens (e.g., key words or low-frequency words that anchor a sentence) are masked early in the forward process, limiting contextual information for accurate reconstruction. To address this, we introduce the *Anchored Diffusion Language Model (ADLM)*, a novel two-stage framework that first predicts distributions over important tokens via an anchor network, and then predicts the likelihoods of missing tokens conditioned on the anchored predictions. ADLM significantly improves test perplexity on LM1B and OpenWebText, achieving up to 25.4\% gains over prior DLMs, and narrows the gap with strong AR baselines. It also achieves state-of-the-art zero-shot generalization across seven benchmarks and surpasses AR models in MAUVE score, which marks the first time a DLM generates better human-like text than an AR model. Theoretically, we derive an Anchored Negative Evidence Lower Bound (ANELBO) objective and show that anchoring improves sample complexity and likelihood modeling. Beyond diffusion, anchoring boosts performance in AR models and enhances reasoning in math and logic tasks, outperforming existing chain-of-thought approaches. Please see our project page: [anchored-diffusion-llm.github.io](https://anchored-diffusion-llm.github.io/) for code and demo.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Litu Rout, Constantine Caramanis, Sanjay Shakkottai
- arxiv_id: 
- openreview_id: E8adS5srds
- anthology_id: 
- pdf_url: https://openreview.net/pdf/3382d1c97cabea9ba146422066b3f69a4a2fd5f3.pdf
- published: 2025
- keywords: discrete diffusion, diffusion language models, large-language models, generative modeling, planning, reasoning, chain-of-thought
