---
title: "Fast and Fluent Diffusion Language Models via Convolutional Decoding and Rejective Fine-tuning"
authors: ["Yeongbin Seo", "Dongha Lee", "Jaehyung Kim", "Jinyoung Yeo"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "spotlight"
arxiv_id: ""
openreview_id: "HvIRFV0J90"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/a61046fa8b228572e39101d599e6daa191f11561.pdf"
published: "2025"
categories: []
keywords: ["diffusion LLM", "large language models", "decoding", "semi-autoregressive", "non-autoregressive decoding"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:12+09:00"
---

# Fast and Fluent Diffusion Language Models via Convolutional Decoding and Rejective Fine-tuning

## Abstract
Autoregressive (AR) language models generate text one token at a time, which limits their inference speed. Diffusion-based language models offer a promising alternative, as they can decode multiple tokens in parallel. However, we identify a key bottleneck in current diffusion LMs: the \textbf{long decoding-window problem}, where tokens generated far from the input context often become irrelevant or repetitive. Previous solutions like semi-autoregressive address this issue by splitting windows into blocks (sacrificing bidirectionality), but we find that this also leads to \textbf{time-interval expansion problem}, sacrificing the speed. Therefore, semi-AR eliminates the main advantages of diffusion models. To overcome this, we propose Convolutional decoding (\textit{Conv}), a normalization-based method that narrows the decoding window without hard segmentation, leading to better fluency and flexibility. Additionally, we introduce Rejecting Rule-based Fine-Tuning (R2FT), a post-hoc training scheme that better aligns tokens at positions far from context. Our methods achieve state-of-the-art results on open-ended generation benchmarks (e.g., AlpacaEval) among diffusion LM baselines, with significantly lower step size than previous works, demonstrating both speed and quality improvements. The code is available online (\url{https://github.com/ybseo-ac/Conv}).

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yeongbin Seo, Dongha Lee, Jaehyung Kim, Jinyoung Yeo
- arxiv_id: 
- openreview_id: HvIRFV0J90
- anthology_id: 
- pdf_url: https://openreview.net/pdf/a61046fa8b228572e39101d599e6daa191f11561.pdf
- published: 2025
- keywords: diffusion LLM, large language models, decoding, semi-autoregressive, non-autoregressive decoding
