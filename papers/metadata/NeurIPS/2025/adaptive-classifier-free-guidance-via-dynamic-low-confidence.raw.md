---
title: "Adaptive Classifier-Free Guidance via Dynamic Low-Confidence Masking"
authors: ["Pengxiang Li", "Shilin Yan", "Jiayin Cai", "Renrui Zhang", "Ruichuan An", "Ziyu Guo", "Xiaowei Gao"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "0EcomthIKh"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/bbc0a12a936b5954e54f220a4dd6710edf20494e.pdf"
published: "2025"
categories: []
keywords: ["diffusion", "absorting kernel", "language model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:20+09:00"
---

# Adaptive Classifier-Free Guidance via Dynamic Low-Confidence Masking

## Abstract
Classifier-Free Guidance (CFG) significantly enhances controllability in generative models by interpolating conditional and unconditional predictions. However, standard CFG often employs a static unconditional input, which can be suboptimal for iterative generation processes where model uncertainty varies dynamically. We introduce Adaptive Classifier-Free Guidance (A-CFG), a novel method that tailors the unconditional input by leveraging the model's instantaneous predictive confidence. At each step of an iterative (masked) diffusion language model, A-CFG identifies tokens in the currently generated sequence for which the model exhibits low confidence. These tokens are temporarily re-masked to create a dynamic, localized unconditional input. This focuses CFG's corrective influence precisely on areas of ambiguity, leading to more effective guidance. We integrate A-CFG into a state-of-the-art masked diffusion language model and demonstrate its efficacy. Experiments on diverse language generation benchmarks show that A-CFG yields substantial improvements over standard CFG, achieving, for instance, a 3.9 point gain on GPQA. Our work highlights the benefit of dynamically adapting guidance mechanisms to model uncertainty in iterative generation.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Pengxiang Li, Shilin Yan, Jiayin Cai, Renrui Zhang, Ruichuan An, Ziyu Guo, Xiaowei Gao
- arxiv_id: 
- openreview_id: 0EcomthIKh
- anthology_id: 
- pdf_url: https://openreview.net/pdf/bbc0a12a936b5954e54f220a4dd6710edf20494e.pdf
- published: 2025
- keywords: diffusion, absorting kernel, language model
