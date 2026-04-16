---
title: "Jump Your Steps: Optimizing Sampling Schedule of Discrete Diffusion Models"
authors: ["Yong-Hyun Park", "Chieh-Hsin Lai", "Satoshi Hayakawa", "Yuhta Takida", "Yuki Mitsufuji"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "pD6TiCpyDR"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/504c7622f5104c2a41ed1054e1919a2d2cd06b37.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion models", "Efficient sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:08+09:00"
---

# Jump Your Steps: Optimizing Sampling Schedule of Discrete Diffusion Models

## Abstract
Diffusion models have seen notable success in continuous domains, leading to the development of discrete diffusion models (DDMs) for discrete variables. Despite recent advances, DDMs face the challenge of slow sampling speeds. While parallel sampling methods like $\tau$-leaping accelerate this process, they introduce _Compounding Decoding Error_ (CDE), where discrepancies arise between the true distribution and the approximation from parallel token generation, leading to degraded sample quality. In this work, we present _Jump Your Steps_ (JYS), a novel approach that optimizes the allocation of discrete sampling timesteps by minimizing CDE without extra computational cost. More precisely, we derive a practical upper bound on CDE and propose an efficient algorithm for searching for the optimal sampling schedule. Extensive experiments across image, music, and text generation show that JYS significantly improves sampling quality, establishing it as a versatile framework for enhancing DDM performance for fast sampling.

## Metadata
- venue: ICLR
- year: 2025
- authors: Yong-Hyun Park, Chieh-Hsin Lai, Satoshi Hayakawa, Yuhta Takida, Yuki Mitsufuji
- arxiv_id: 
- openreview_id: pD6TiCpyDR
- anthology_id: 
- pdf_url: https://openreview.net/pdf/504c7622f5104c2a41ed1054e1919a2d2cd06b37.pdf
- published: 2025
- keywords: Discrete diffusion models, Efficient sampling
