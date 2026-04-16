---
title: "Hierarchy Decoding: A Training-free Parallel Decoding Strategy  for Diffusion Large Language Models"
authors: ["Xiaojing Qi", "Lun Du", "Xinyuan Zhang", "Lanning Wei", "Tao Jin", "Da Zheng"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ZsIQUjQtdW"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/3e527e180a0054ec18ca932770e7bc309e623526.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Large Language Models", "Inference Acceleration"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:46+09:00"
---

# Hierarchy Decoding: A Training-free Parallel Decoding Strategy  for Diffusion Large Language Models

## Abstract
The utilization of large language models (LLMs) has become increasingly widespread, and has attracted considerable attention. Although the emergence of discrete diffusion large language models (dLLMs) mitigates the inference latency inherent in autoregressive LLM decoding, its computational overhead remains substantial. To address this challenge, we propose Hierarchy-dLLM, a hierarchical decoding framework inspired by the divide-and-conquer principle. Our method recursively partitions masked spans into smaller sub-decoding areas and decodes tokens according to their confidence, which substantially increases the number of tokens generated per forward pass and improves information utilization. Extensive experiments conducted on multiple benchmarks demonstrate that Hierarchy-dLLM achieves accuracy comparable to or even surpassing existing baselines. Meanwhile, it is up to 17× faster than vanilla decoding and about 1.5× faster than the Fast-dLLM. These results establish hierarchical decoding as a practical solution for efficient dLLMs inference.

## Metadata
- venue: ICLR
- year: 2026
- authors: Xiaojing Qi, Lun Du, Xinyuan Zhang, Lanning Wei, Tao Jin, Da Zheng
- arxiv_id: 
- openreview_id: ZsIQUjQtdW
- anthology_id: 
- pdf_url: https://openreview.net/pdf/3e527e180a0054ec18ca932770e7bc309e623526.pdf
- published: 2026
- keywords: Diffusion Large Language Models, Inference Acceleration
