---
title: "Beyond Fixed: Training-Free Variable-Length Denoising for Diffusion Large Language Models"
authors: ["Jinsong Li", "Xiaoyi Dong", "Yuhang Zang", "Yuhang Cao", "Jiaqi Wang", "Dahua Lin"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Ic2A2gCseC"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/561d6804bbbdbb4c1287d41b820c69dd2da84b2c.pdf"
published: "2026"
categories: []
keywords: ["Large Language Models", "Diffusion Language Model", "Training-Free"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:59+09:00"
---

# Beyond Fixed: Training-Free Variable-Length Denoising for Diffusion Large Language Models

## Abstract
Diffusion Large Language Models (DLLMs) are emerging as a powerful alternative to the dominant Autoregressive Large Language Models, offering efficient parallel generation and capable global context modeling. However, the practical application of DLLMs is hindered by a critical architectural constraint: the need for a statically predefined generation length.  This static length allocation leads to a problematic trade-off: insufficient lengths cripple performance on complex tasks, while excessive lengths incur significant computational overhead and sometimes result in performance degradation.  While the inference framework is rigid, we observe that the model itself possesses internal signals that correlate with the optimal response length for a given task.  To bridge this gap, we leverage these latent signals and introduce DAEDAL, a novel training-free denoising strategy that enables Dynamic Adaptive Length Expansion for Diffusion Large Language Models.  DAEDAL operates in two phases: 1) Before the denoising process, DAEDAL starts from a short initial length and iteratively expands it to a coarse task-appropriate length, guided by a sequence completion metric.  2) During the denoising process, DAEDAL dynamically intervenes by pinpointing and expanding insufficient generation regions through mask token insertion, ensuring the final output is fully developed. Extensive experiments on DLLMs demonstrate that DAEDAL achieves performance comparable, and in some cases superior, to meticulously tuned fixed-length baselines, while simultaneously enhancing computational efficiency by achieving a higher effective token ratio. By resolving the static length constraint, DAEDAL unlocks new potential for DLLMs, bridging a critical gap with their Autoregressive counterparts and paving the way for more efficient and capable generation.

## Metadata
- venue: ICLR
- year: 2026
- authors: Jinsong Li, Xiaoyi Dong, Yuhang Zang, Yuhang Cao, Jiaqi Wang, Dahua Lin
- arxiv_id: 
- openreview_id: Ic2A2gCseC
- anthology_id: 
- pdf_url: https://openreview.net/pdf/561d6804bbbdbb4c1287d41b820c69dd2da84b2c.pdf
- published: 2026
- keywords: Large Language Models, Diffusion Language Model, Training-Free
