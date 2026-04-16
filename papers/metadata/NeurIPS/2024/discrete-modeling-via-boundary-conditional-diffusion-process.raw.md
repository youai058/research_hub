---
title: "Discrete Modeling via Boundary Conditional Diffusion Processes"
authors: ["Yuxuan Gu", "Xiaocheng Feng", "Lei Huang", "Yingsheng Wu", "Zekun Zhou", "Weihong Zhong", "kun Zhu", "Bing Qin"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "7AWMTPMZES"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7f76468ef9524e51fc230dd01d451a25d531af01.pdf"
published: "2024"
categories: []
keywords: ["Diffusion Models", "Discrete Modeling", "Language Generation", "Discrete Image Generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:32+09:00"
---

# Discrete Modeling via Boundary Conditional Diffusion Processes

## Abstract
We present an novel framework for efficiently and effectively extending the powerful continuous diffusion processes to discrete modeling.
Previous approaches have suffered from the discrepancy between discrete data and continuous modeling.
Our study reveals that the absence of guidance from discrete boundaries in learning probability contours is one of the main reasons.
To address this issue, we propose a two-step forward process that first estimates the boundary as a prior distribution and then rescales the forward trajectory to construct a boundary conditional diffusion model.
The reverse process is proportionally adjusted to guarantee that the learned contours yield more precise discrete data.
Experimental results indicate that our approach achieves strong performance in both language modeling and discrete image generation tasks.
In language modeling, our approach surpasses previous state-of-the-art continuous diffusion language models in three translation tasks and a summarization task, while also demonstrating competitive performance compared to auto-regressive transformers. Moreover, our method achieves comparable results to continuous diffusion models when using discrete ordinal pixels and establishes a new state-of-the-art for categorical image generation on the Cifar-10 dataset.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Yuxuan Gu, Xiaocheng Feng, Lei Huang, Yingsheng Wu, Zekun Zhou, Weihong Zhong, kun Zhu, Bing Qin
- arxiv_id: 
- openreview_id: 7AWMTPMZES
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7f76468ef9524e51fc230dd01d451a25d531af01.pdf
- published: 2024
- keywords: Diffusion Models, Discrete Modeling, Language Generation, Discrete Image Generation
