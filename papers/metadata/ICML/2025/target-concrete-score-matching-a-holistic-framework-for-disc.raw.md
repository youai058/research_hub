---
title: "Target Concrete Score Matching: A Holistic Framework for Discrete Diffusion"
authors: ["Ruixiang ZHANG", "Shuangfei Zhai", "Yizhe Zhang", "James Thornton", "Zijing Ou", "Joshua M. Susskind", "Navdeep Jaitly"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ZMrdvSm7xi"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/addf0436108c1b5fd8335a62eaa0efdce58401b3.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion", "concrete score", "discrete flow matching"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:25+09:00"
---

# Target Concrete Score Matching: A Holistic Framework for Discrete Diffusion

## Abstract
Discrete diffusion is a promising framework for modeling and generating discrete data.
In this work, we present Target Concrete Score Matching (TCSM), a novel and versatile objective for training and fine-tuning discrete diffusion models.
TCSM provides a general framework with broad applicability. It supports pre-training discrete diffusion models directly from data samples, and many existing discrete diffusion approaches naturally emerge as special cases of our more general TCSM framework.
Furthermore, the same TCSM objective extends to post-training of discrete diffusion models, including fine-tuning using reward functions or preference data, and distillation of knowledge from pre-trained autoregressive models.
These new capabilities stem from the core idea of TCSM, estimating the concrete score of the target distribution, which resides in the original (clean) data space. This allows seamless integration with reward functions and pre-trained models, which inherently only operate in the clean data space rather than the noisy intermediate spaces of diffusion processes.
Our experiments on language modeling tasks demonstrate that TCSM matches or surpasses current methods. Additionally, TCSM is versatile, applicable to both pre-training and post-training scenarios, offering greater flexibility and sample efficiency.

## Metadata
- venue: ICML
- year: 2025
- authors: Ruixiang ZHANG, Shuangfei Zhai, Yizhe Zhang, James Thornton, Zijing Ou, Joshua M. Susskind, Navdeep Jaitly
- arxiv_id: 
- openreview_id: ZMrdvSm7xi
- anthology_id: 
- pdf_url: https://openreview.net/pdf/addf0436108c1b5fd8335a62eaa0efdce58401b3.pdf
- published: 2025
- keywords: discrete diffusion, concrete score, discrete flow matching
