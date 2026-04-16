---
title: "DiffusionBlocks: Block-wise Neural Network Training via Diffusion Interpretation"
authors: ["Makoto Shing", "Masanori Koyama", "Takuya Akiba"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "pwVSmK71cS"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/39667b1b20532c9d54bd88fbd2d05532d537ebd4.pdf"
published: "2026"
categories: []
keywords: ["block-wise training", "backpropagation-free training", "memory-efficient training"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:53+09:00"
---

# DiffusionBlocks: Block-wise Neural Network Training via Diffusion Interpretation

## Abstract
End-to-end backpropagation requires storing activations throughout all layers, creating memory bottlenecks that limit model scalability. Existing block-wise training methods offer means to alleviate this problem, but they rely on ad-hoc local objectives and remain largely unexplored beyond classification tasks. We propose $\textit{DiffusionBlocks}$, a principled framework for transforming transformer-based networks into genuinely independent trainable blocks that maintain competitive performance with end-to-end training. Our key insight leverages the fact that residual connections naturally correspond to updates in a dynamical system. With minimal modifications to this system, we can convert the updates to those of a denoising process, where each block can be learned independently by leveraging the score matching objective. This independence enables training with gradients for only one block at a time, thereby reducing memory requirements in proportion to the number of blocks. Our experiments on a range of transformer architectures (vision, diffusion, autoregressive, recurrent-depth, and masked diffusion) demonstrate that DiffusionBlocks training matches the performance of end-to-end training while enabling scalable block-wise training on practical tasks beyond small-scale classification. DiffusionBlocks provides a theoretically grounded approach that successfully scales to modern generative tasks across diverse architectures.

## Metadata
- venue: ICLR
- year: 2026
- authors: Makoto Shing, Masanori Koyama, Takuya Akiba
- arxiv_id: 
- openreview_id: pwVSmK71cS
- anthology_id: 
- pdf_url: https://openreview.net/pdf/39667b1b20532c9d54bd88fbd2d05532d537ebd4.pdf
- published: 2026
- keywords: block-wise training, backpropagation-free training, memory-efficient training
