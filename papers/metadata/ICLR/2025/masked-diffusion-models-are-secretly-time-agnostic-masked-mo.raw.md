---
title: "Masked Diffusion Models are Secretly Time-Agnostic Masked Models and Exploit Inaccurate Categorical Sampling"
authors: ["Kaiwen Zheng", "Yongxin Chen", "Hanzi Mao", "Ming-Yu Liu", "Jun Zhu", "Qinsheng Zhang"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "CTC7CmirNr"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/fcb2de9e5b6335d6c0cfac5b47932894776f3f0d.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion models", "masked models", "language modeling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:09+09:00"
---

# Masked Diffusion Models are Secretly Time-Agnostic Masked Models and Exploit Inaccurate Categorical Sampling

## Abstract
Masked diffusion models (MDMs) have emerged as a popular research topic for generative modeling of discrete data, thanks to their superior performance over other discrete diffusion models, and are rivaling the auto-regressive models (ARMs) for language modeling tasks. The recent effort in simplifying the masked diffusion framework further leads to alignment with continuous-space diffusion models and more principled training and sampling recipes. 
In this paper, however, we reveal that both training and sampling of MDMs are theoretically free from the time variable, arguably the key signature of diffusion models, and are instead equivalent to masked models. The connection on the sampling aspect is drawn by our proposed first-hitting sampler (FHS). Specifically, we show that the FHS is theoretically equivalent to MDMs' original generation process while significantly alleviating the time-consuming categorical sampling and achieving a 20$\times$ speedup. In addition, our investigation raises doubts about whether MDMs can truly beat ARMs in text generation. We identify, for the first time, an underlying numerical issue, even with the commonly used 32-bit floating-point precision, which results in inaccurate categorical sampling. 
We show that it lowers the effective temperature both theoretically and empirically, and the resulting decrease in token diversity makes previous evaluations, which assess the generation quality solely through the incomplete generative perplexity metric, somewhat unfair.

## Metadata
- venue: ICLR
- year: 2025
- authors: Kaiwen Zheng, Yongxin Chen, Hanzi Mao, Ming-Yu Liu, Jun Zhu, Qinsheng Zhang
- arxiv_id: 
- openreview_id: CTC7CmirNr
- anthology_id: 
- pdf_url: https://openreview.net/pdf/fcb2de9e5b6335d6c0cfac5b47932894776f3f0d.pdf
- published: 2025
- keywords: discrete diffusion models, masked models, language modeling
