---
title: "Scaling Diffusion Language Models via Adaptation from Autoregressive Models"
authors: ["Shansan Gong", "Shivam Agarwal", "Yizhe Zhang", "Jiacheng Ye", "Lin Zheng", "Mukai Li", "Chenxin An", "Peilin Zhao", "Wei Bi", "Jiawei Han", "Hao Peng", "Lingpeng Kong"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "j1tSLYKwg8"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/c3a1e897602b8662f313718809418fd3d737a5e1.pdf"
published: "2025"
categories: []
keywords: ["diffusion models; diffusion language models; text diffusion models; discrete diffusion models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:07+09:00"
---

# Scaling Diffusion Language Models via Adaptation from Autoregressive Models

## Abstract
Diffusion Language Models (DLMs) have emerged as a promising new paradigm for text generative modeling, potentially addressing limitations of autoregressive (AR) models. However, current DLMs have been studied at a smaller scale compared to their AR counterparts and lack fair comparison on language modeling benchmarks. Additionally, training diffusion models from scratch at scale remains challenging. Given the prevalence of open-source AR language models, we propose adapting these models to build text diffusion models. We demonstrate connections between AR and diffusion modeling objectives and introduce a simple continual pre-training approach for training diffusion models. Through systematic evaluation on language modeling, reasoning, and commonsense benchmarks, we show that we can convert AR models ranging from 127M to 7B parameters (GPT2 and LLaMA) into diffusion models DiffuGPT and DiffuLLaMA, using less than 200B tokens for training. Our experimental results reveal that these models outperform earlier DLMs and are competitive with their AR counterparts. We release a suite of DLMs (127M-355M-7B) capable of generating fluent text, performing in-context learning, filling in the middle without prompt re-ordering, and following instructions.

## Metadata
- venue: ICLR
- year: 2025
- authors: Shansan Gong, Shivam Agarwal, Yizhe Zhang, Jiacheng Ye, Lin Zheng, Mukai Li, Chenxin An, Peilin Zhao, Wei Bi, Jiawei Han, Hao Peng, Lingpeng Kong
- arxiv_id: 
- openreview_id: j1tSLYKwg8
- anthology_id: 
- pdf_url: https://openreview.net/pdf/c3a1e897602b8662f313718809418fd3d737a5e1.pdf
- published: 2025
- keywords: diffusion models; diffusion language models; text diffusion models; discrete diffusion models
