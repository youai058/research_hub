---
title: "Uniform Discrete Diffusion with Metric Path for Video Generation"
authors: ["Haoge Deng", "Ting Pan", "Fan Zhang", "Yang Liu", "Zhuoyan Luo", "Yufeng Cui", "Wenxuan Wang", "Chunhua Shen", "Shiguang Shan", "Zhaoxiang Zhang", "Xinlong Wang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "GFU5yCbILk"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/b7fc1c19cfbdf6aa051bccd8cc7f4d139ed400d8.pdf"
published: "2026"
categories: []
keywords: ["Text-to-Video Generation", "Discrete-valued Space"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:52+09:00"
---

# Uniform Discrete Diffusion with Metric Path for Video Generation

## Abstract
Continuous-space video generation has advanced rapidly, while discrete approaches lag behind due to error accumulation and long-context inconsistency. In this work, we revisit discrete generative modeling and present Uniform discRete diffuSion with metric pAth (URSA), a simple yet powerful framework that bridges the gap with continuous approaches for the scalable video generation. At its core, URSA formulates the video generation task as an iterative global refinement of discrete spatiotemporal tokens. It integrates two key designs: a Linearized Metric Path and a Resolution-dependent Timestep Shifting mechanism. These designs enable URSA to scale efficiently to high-resolution image synthesis and long-duration video generation, while requiring significantly fewer inference steps. Additionally, we introduce an asynchronous temporal fine-tuning strategy that unifies versatile tasks within a single model, including interpolation and image-to-video generation. Extensive experiments on challenging video and image generation benchmarks demonstrate that URSA consistently outperforms existing discrete methods and achieves performance comparable to state-of-the-art continuous diffusion methods. Code and models are available at https://github.com/baaivision/URSA.

## Metadata
- venue: ICLR
- year: 2026
- authors: Haoge Deng, Ting Pan, Fan Zhang, Yang Liu, Zhuoyan Luo, Yufeng Cui, Wenxuan Wang, Chunhua Shen, Shiguang Shan, Zhaoxiang Zhang, Xinlong Wang
- arxiv_id: 
- openreview_id: GFU5yCbILk
- anthology_id: 
- pdf_url: https://openreview.net/pdf/b7fc1c19cfbdf6aa051bccd8cc7f4d139ed400d8.pdf
- published: 2026
- keywords: Text-to-Video Generation, Discrete-valued Space
