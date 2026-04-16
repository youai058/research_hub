---
title: "Diffuse, Sample, Project: Plug-And-Play Controllable Graph Generation"
authors: ["Kartik Sharma", "Srijan Kumar", "Rakshit Trivedi"]
venue: "ICML"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ia0Z8d1DbY"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/bfb55d738e2cf5c5c7f735b36cbe2c1576bde0fe.pdf"
published: "2024"
categories: []
keywords: []
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:35+09:00"
---

# Diffuse, Sample, Project: Plug-And-Play Controllable Graph Generation

## Abstract
Diffusion models lend transformative capabilities to the graph generation task, yet controlling the properties of the generated graphs remains challenging. Recent approaches augment support for controlling soft, differentiable properties but they fail to handle user-specified hard constraints that are non-differentiable. This often results in vague control, unsuitable for applications like drug discovery that demand satisfaction of precise constraints, e.g., the maximum number of bonds. To address this, we formalize the problem of controlled graph generation and introduce PRODIGY (PROjected DIffusion for controlled Graph Generation), an innovative plug-and-play approach enabling the generation of graphs with precise control, from any pre-trained diffusion model. PRODIGY employs a novel operator to project the samples at each diffusion step onto the specified constrained space. For a large class of practical constraints and a variety of graphs, our extensive experiments demonstrate that PRODIGY empowers state-of-the-art continuous and discrete diffusion models to produce graphs meeting specific, hard constraints. Our approach achieves up to 100% constraint satisfaction for non-attributed and molecular graphs, under a variety of constraints, marking a significant step forward in precise, interpretable graph generation. Code is provided on the project webpage: [https://prodigy-diffusion.github.io/](https://prodigy-diffusion.github.io/).

## Metadata
- venue: ICML
- year: 2024
- authors: Kartik Sharma, Srijan Kumar, Rakshit Trivedi
- arxiv_id: 
- openreview_id: ia0Z8d1DbY
- anthology_id: 
- pdf_url: https://openreview.net/pdf/bfb55d738e2cf5c5c7f735b36cbe2c1576bde0fe.pdf
- published: 2024
