---
title: "Fast-dLLM v2: Efficient Block-Diffusion LLM"
authors: ["Chengyue Wu", "Hao Zhang", "Shuchen Xue", "Shizhe Diao", "Yonggan Fu", "Zhijian Liu", "Pavlo Molchanov", "Ping Luo", "Song Han", "Enze Xie"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "1NZ3DHF9nT"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/9a049aac1a1d04863de1e656e56329ff51eeb800.pdf"
published: "2026"
categories: []
keywords: ["Diffusion LLM", "Efficient AI"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:57+09:00"
---

# Fast-dLLM v2: Efficient Block-Diffusion LLM

## Abstract
Autoregressive (AR) large language models (LLMs) have achieved remarkable performance across a wide range of natural language tasks, yet their inherent sequential decoding limits inference efficiency. In this work, we propose Fast-dLLM v2, a carefully designed block diffusion language model (dLLM) that efficiently adapts pretrained AR models into dLLMs for parallel text generation—requiring only ∼1B tokens of fine-tuning. This represents a 500× reduction in training data compared to full-attention diffusion LLMs such as Dream (580B tokens), while preserving the original model’s performance. Our approach introduces a novel training recipe that combines a block diffusion mechanism with a complementary attention mask, enabling blockwise bidirectional context modeling without sacrificing AR training objectives. To further accelerate decoding, we design a hierarchical caching mechanism: a block-level cache that stores historical context representations across blocks, and a sub-block cache that enables efficient parallel generation within partially decoded blocks. Coupled with our parallel decoding pipeline, Fast-dLLM v2 achieves up to 2.5× speedup over standard AR decoding without compromising generation quality. Extensive experiments across diverse benchmarks demonstrate that Fast-dLLM v2 matches or surpasses AR baselines in accuracy, while delivering state-of-the-art efficiency among dLLMs—marking a significant step toward the practical deployment of fast and accurate LLMs.

## Metadata
- venue: ICLR
- year: 2026
- authors: Chengyue Wu, Hao Zhang, Shuchen Xue, Shizhe Diao, Yonggan Fu, Zhijian Liu, Pavlo Molchanov, Ping Luo, Song Han, Enze Xie
- arxiv_id: 
- openreview_id: 1NZ3DHF9nT
- anthology_id: 
- pdf_url: https://openreview.net/pdf/9a049aac1a1d04863de1e656e56329ff51eeb800.pdf
- published: 2026
- keywords: Diffusion LLM, Efficient AI
