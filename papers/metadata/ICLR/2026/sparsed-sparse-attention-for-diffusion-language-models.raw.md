---
title: "SparseD: Sparse Attention for Diffusion Language Models"
authors: ["Zeqing Wang", "Gongfan Fang", "Xinyin Ma", "Xingyi Yang", "Xinchao Wang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "dwbrZtYP04"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/b1e141756ecd708a3263885d0242ffdcd522cc89.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Language Models", "Sparse Attention"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:58+09:00"
---

# SparseD: Sparse Attention for Diffusion Language Models

## Abstract
While diffusion language models (DLMs) offer a promising alternative to autoregressive models (ARs), existing open-source DLMs suffer from high inference latency. This bottleneck is mainly due to the attention’s quadratic complexity with respect to context length in computing all query–key pairs.
Intuitively, to reduce this complexity, a natural strategy is to restrict attention to sparse patterns that retain only the most relevant connections. 
Such approaches are well-established in ARs, where attention follows fixed and clearly defined sparse patterns.
However, in DLMs, we observe distinct sparsity behaviors: (1) attention patterns vary across heads, (2) attention patterns in each head remain highly similar across denoising steps, and (3) early denoising steps are critical for generation.
These findings render sparse attention methods designed for ARs largely incompatible with DLMs, as they fail to capture head-specific structures and risk degrading generation when applied in early denoising steps.
To address these challenges, we propose **SparseD**, a novel sparse attention method for DLMs. 
Leveraging the observations, SparseD only requires pre-computing head-specific sparse patterns one time, and reuses them across all steps. This prevents recomputing sparse patterns at each denoising step.
Meanwhile, SparseD uses full attention in the early steps, then switches to sparse attention later to maintain generation quality. 
Together, these establish SparseD as a practical and efficient solution for deploying DLMs in long-context applications. Experimental results demonstrate that SparseD  achieves lossless acceleration, delivering up to $1.50\times$ speedup over FlashAttention at a 64k context length with 1,024 denoising steps. Code is available at https://github.com/INV-WZQ/SparseD.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zeqing Wang, Gongfan Fang, Xinyin Ma, Xingyi Yang, Xinchao Wang
- arxiv_id: 
- openreview_id: dwbrZtYP04
- anthology_id: 
- pdf_url: https://openreview.net/pdf/b1e141756ecd708a3263885d0242ffdcd522cc89.pdf
- published: 2026
- keywords: Diffusion Language Models, Sparse Attention
