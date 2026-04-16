---
title: "Ultra-Fast Language Generation via Discrete Diffusion Divergence Instruct"
authors: ["Haoyang Zheng", "Xinyang Liu", "Xiangrui Kong", "Nan Jiang", "Zheyuan Hu", "Weijian Luo", "Wei Deng", "Guang Lin"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "mtdyZsa47V"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e2640d03c8e3c902787b611f3ee0c0a0ae8dac30.pdf"
published: "2026"
categories: []
keywords: ["diffusion language models", "distillation", "integral KL divergence", "large language models", "generative modeling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:47+09:00"
---

# Ultra-Fast Language Generation via Discrete Diffusion Divergence Instruct

## Abstract
Fast and high-quality language generation is the holy grail that people pursue in the age of AI. In this work, we introduce **Di**screte **Di**ffusion Divergence **Instruct** (**DiDi-Instruct**), a training-based method that initializes from a pre-trained diffusion large language model (dLLM) and distills a few-step student for fast generation. The model distilled with DiDi-Instruct matches or surpasses its dLLM teacher and the GPT-2 baseline while providing up to **64$\times$ acceleration**. The theoretical foundation of DiDi-Instruct is a novel framework based on integral KL-divergence minimization, which leads to a practical training algorithm. We further introduce *grouped reward normalization, intermediate-state matching, and the reward-guided ancestral sampler* to improve *training stability, model coverage, and inference quality*. On the OpenWebText benchmark, DiDi-Instruct achieves perplexity ranging from 62.2 (8 NFEs) to 18.4 (128 NFEs), outperforming prior accelerated dLLMs and the GPT-2 baseline. These gains incur a negligible entropy loss (around $1$%) and reduce additional training wall-clock time by **more than $20\times$** compared to competing dLLM distillation methods. We further validate the robustness and effectiveness of DiDi-Instruct through extensive ablation studies, model scaling, downstream task evaluations, and unconditional protein sequence generation. In conclusion, DiDi-Instruct enables efficient and effective distillation for language generation in the blink of an eye.

## Metadata
- venue: ICLR
- year: 2026
- authors: Haoyang Zheng, Xinyang Liu, Xiangrui Kong, Nan Jiang, Zheyuan Hu, Weijian Luo, Wei Deng, Guang Lin
- arxiv_id: 
- openreview_id: mtdyZsa47V
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e2640d03c8e3c902787b611f3ee0c0a0ae8dac30.pdf
- published: 2026
- keywords: diffusion language models, distillation, integral KL divergence, large language models, generative modeling
