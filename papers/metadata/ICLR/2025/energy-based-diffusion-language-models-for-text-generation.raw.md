---
title: "Energy-Based Diffusion Language Models for Text Generation"
authors: ["Minkai Xu", "Tomas Geffner", "Karsten Kreis", "Weili Nie", "Yilun Xu", "Jure Leskovec", "Stefano Ermon", "Arash Vahdat"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "sL2F9YCMXf"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f8373a0460768de2d320d97401d98a21229e4c57.pdf"
published: "2025"
categories: []
keywords: ["Language Models", "Discrete Diffusion Models", "Energy-based Models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:07+09:00"
---

# Energy-Based Diffusion Language Models for Text Generation

## Abstract
Despite remarkable progress in autoregressive language models, alternative generative paradigms beyond left-to-right generation are still being actively explored. Discrete diffusion models, with the capacity for parallel generation, have recently emerged as a promising alternative. Unfortunately, these models still underperform the autoregressive counterparts, with the performance gap increasing when reducing the number of sampling steps. Our analysis reveals that this degradation is a consequence of an imperfect approximation used by diffusion models. In this work, we propose Energy-based Diffusion Language Model (EDLM), an energy-based model operating at the full sequence level for each diffusion step, introduced to improve the underlying approximation used by diffusion models. More specifically, we introduce an EBM in a residual form, and show that its parameters can be obtained by leveraging a pretrained autoregressive model or by finetuning a bidirectional transformer via noise contrastive estimation. We also propose an efficient generation algorithm via parallel important sampling. Comprehensive experiments on language modeling benchmarks show that our model can consistently outperform state-of-the-art diffusion models by a significant margin, and approaches autoregressive models' perplexity. We further show that, without any generation performance drop, our framework offers a 1.3x sampling speedup over existing diffusion models. Reproduced code is available at https://github.com/MinkaiXu/Energy-Diffusion-LLM.

## Metadata
- venue: ICLR
- year: 2025
- authors: Minkai Xu, Tomas Geffner, Karsten Kreis, Weili Nie, Yilun Xu, Jure Leskovec, Stefano Ermon, Arash Vahdat
- arxiv_id: 
- openreview_id: sL2F9YCMXf
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f8373a0460768de2d320d97401d98a21229e4c57.pdf
- published: 2025
- keywords: Language Models, Discrete Diffusion Models, Energy-based Models
