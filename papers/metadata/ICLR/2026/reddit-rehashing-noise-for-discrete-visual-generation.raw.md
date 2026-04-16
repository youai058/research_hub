---
title: "ReDDiT: Rehashing Noise for Discrete Visual Generation"
authors: ["Tianren Ma", "Xiaosong Zhang", "Boyu Yang", "Junlan Feng", "Qixiang Ye"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "7R8ohzWB4i"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/5993acfbba002cf4ace016969e3955688b36c93a.pdf"
published: "2026"
categories: []
keywords: ["Discrete Diffusion", "Masked Diffusion", "Image Generation", "Noise Design"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:51+09:00"
---

# ReDDiT: Rehashing Noise for Discrete Visual Generation

## Abstract
In the visual generative area, discrete diffusion models are gaining traction for their efficiency and compatibility. However, pioneered attempts still fall behind their continuous counterparts, which we attribute to noise (absorbing state) design
and sampling heuristics. In this study, we propose a rehashing noise approach for discrete diffusion transformer (termed **ReDDiT**), with the aim to extend absorbing states and improve expressive capacity of discrete diffusion models. ReDDiT enriches the potential paths that latent variables traverse during training with randomized multi-index corruption. The derived rehash sampler, which reverses the randomized absorbing paths, guarantees high diversity and low discrepancy of the generation process. These reformulations lead to more consistent and competitive generation quality, mitigating the need for heavily tuned randomness. Experiments show that ReDDiT significantly outperforms the baseline model (reducing gFID from 6.18 to **1.61**) and is on par with the continuous counterparts. The code and models will be publicly available.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tianren Ma, Xiaosong Zhang, Boyu Yang, Junlan Feng, Qixiang Ye
- arxiv_id: 
- openreview_id: 7R8ohzWB4i
- anthology_id: 
- pdf_url: https://openreview.net/pdf/5993acfbba002cf4ace016969e3955688b36c93a.pdf
- published: 2026
- keywords: Discrete Diffusion, Masked Diffusion, Image Generation, Noise Design
