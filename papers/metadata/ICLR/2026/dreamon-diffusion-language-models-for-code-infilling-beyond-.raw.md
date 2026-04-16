---
title: "DreamOn: Diffusion Language Models For Code Infilling Beyond Fixed-size Canvas"
authors: ["Zirui Wu", "Lin Zheng", "Zhihui Xie", "Jiacheng Ye", "Jiahui Gao", "Shansan Gong", "Yansong Feng", "Zhenguo Li", "Wei Bi", "Guorui Zhou", "Lingpeng Kong"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "EQTPmqukiU"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e3377f2de703867cd8f9b243c8d6062681044d60.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Language Models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:47+09:00"
---

# DreamOn: Diffusion Language Models For Code Infilling Beyond Fixed-size Canvas

## Abstract
Diffusion Language Models (DLMs) present a compelling alternative to autoregressive models, offering flexible, any-order infilling without specialized prompting design. However, their practical utility is blocked by a critical limitation: the requirement of a fixed-length masked sequence for generation. This constraint severely degrades code infilling performance when the predefined mask size mismatches the ideal completion length. 
To address this, we propose DreamOn, a novel diffusion framework that enables dynamic, variable-length generation. DreamOn augments the diffusion process with two length control states, allowing the model to autonomously expand or contract the output length based solely on its own predictions. We integrate this mechanism into existing DLMs with minimal modifications to the training objective and no architectural changes. 
Built upon Dream-Coder-7B and DiffuCoder-7B, DreamOn achieves infilling performance on par with state-of-the-art autoregressive models on HumanEval-Infilling and SantaCoder-FIM and matches oracle performance achieved with ground-truth length.
Our work removes a fundamental barrier to the practical deployment of DLMs, significantly advancing their flexibility and applicability for variable-length generation. 
Our code is available at https://github.com/DreamLM/DreamOn.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zirui Wu, Lin Zheng, Zhihui Xie, Jiacheng Ye, Jiahui Gao, Shansan Gong, Yansong Feng, Zhenguo Li, Wei Bi, Guorui Zhou, Lingpeng Kong
- arxiv_id: 
- openreview_id: EQTPmqukiU
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e3377f2de703867cd8f9b243c8d6062681044d60.pdf
- published: 2026
- keywords: Diffusion Language Models
