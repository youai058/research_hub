---
title: "Fast Sampling via Discrete Non-Markov Diffusion Models with Predetermined Transition Time"
authors: ["Zixiang Chen", "Huizhuo Yuan", "Yongqian Li", "Yiwen Kou", "Junkai Zhang", "Quanquan Gu"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "KkYZmepjHn"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/cd03a087df1388277628e04341f404d254d386b1.pdf"
published: "2024"
categories: []
keywords: ["discrete Diffusion", "sampling acceleration", "text generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:31+09:00"
---

# Fast Sampling via Discrete Non-Markov Diffusion Models with Predetermined Transition Time

## Abstract
Discrete diffusion models have emerged as powerful tools for high-quality data generation. Despite their success in discrete spaces, such as text generation tasks, the acceleration of discrete diffusion models remains under-explored. In this paper, we propose discrete non-Markov diffusion models (DNDM), which naturally induce the predetermined transition time set. This enables a training-free sampling algorithm that significantly reduces the number of function evaluations (i.e., calls to the neural network), making the sampling process much faster. Furthermore, we study the transition from finite to infinite step sampling, offering new insights into bridging the gap between discrete and continuous-time processes for discrete diffusion models. Extensive experiments on natural language generation and machine translation tasks demonstrate the superior performance of our method in terms of both generation speed and sample quality compared to existing methods for discrete diffusion models. Codes are available at \url{https://github.com/uclaml/DNDM}.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Zixiang Chen, Huizhuo Yuan, Yongqian Li, Yiwen Kou, Junkai Zhang, Quanquan Gu
- arxiv_id: 
- openreview_id: KkYZmepjHn
- anthology_id: 
- pdf_url: https://openreview.net/pdf/cd03a087df1388277628e04341f404d254d386b1.pdf
- published: 2024
- keywords: discrete Diffusion, sampling acceleration, text generation
