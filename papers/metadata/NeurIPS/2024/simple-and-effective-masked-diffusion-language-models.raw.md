---
title: "Simple and Effective Masked Diffusion Language Models"
authors: ["Subham Sekhar Sahoo", "Marianne Arriola", "Yair Schiff", "Aaron Gokaslan", "Edgar Mariano Marroquin", "Justin T Chiu", "Alexander M Rush", "Volodymyr Kuleshov"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "L4uaAR4ArM"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/3a7ac707cefd8a4120d5e11741324aa678d7ce77.pdf"
published: "2024"
categories: []
keywords: ["Text Diffusion", "Generative Models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:31+09:00"
---

# Simple and Effective Masked Diffusion Language Models

## Abstract
While diffusion models excel at generating high-quality images, prior work reports a significant performance gap between diffusion and autoregressive (AR) methods in language modeling.
In this work, we show that simple masked discrete diffusion is more performant than previously thought.
We apply an effective training recipe that improves the performance of masked diffusion models and derive a simplified, Rao-Blackwellized objective that results in additional improvements.
Our objective has a simple form&mdash;it is a mixture of classical masked language modeling losses&mdash;and can be used to train encoder-only language models that admit efficient samplers, including ones that can generate arbitrary lengths of text semi-autoregressively like a traditional language model.
On language modeling benchmarks, a range of masked diffusion models trained with modern engineering practices achieves a new state-of-the-art among diffusion models, and approaches AR perplexity. We provide the code, along with a blog post and video tutorial on the project page: https://s-sahoo.com/mdlm

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Subham Sekhar Sahoo, Marianne Arriola, Yair Schiff, Aaron Gokaslan, Edgar Mariano Marroquin, Justin T Chiu, Alexander M Rush, Volodymyr Kuleshov
- arxiv_id: 
- openreview_id: L4uaAR4ArM
- anthology_id: 
- pdf_url: https://openreview.net/pdf/3a7ac707cefd8a4120d5e11741324aa678d7ce77.pdf
- published: 2024
- keywords: Text Diffusion, Generative Models
