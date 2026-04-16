---
title: "Train for the Worst, Plan for the Best: Understanding Token Ordering in Masked Diffusions"
authors: ["Jaeyeon Kim", "Kulin Shah", "Vasilis Kontonis", "Sham M. Kakade", "Sitan Chen"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "DjJmre5IkP"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7e935b971b9d9395e3cab168c632b7c372545aed.pdf"
published: "2025"
categories: []
keywords: ["Discrete Diffusion models", "Masked Diffusion Models", "Diffusion Models", "Learning Theory", "Inference-Time Strategy"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:23+09:00"
---

# Train for the Worst, Plan for the Best: Understanding Token Ordering in Masked Diffusions

## Abstract
In recent years, masked diffusion models (MDMs) have emerged as a promising alternative approach for generative modeling over discrete domains. Compared to autoregressive models (ARMs), MDMs trade off complexity at training time with flexibility at inference time. At training time, they must learn to solve an exponentially large number of infilling problems, but at inference time, they can decode tokens in essentially arbitrary order. In this work we closely examine these two competing effects. On the training front, we theoretically and empirically demonstrate that MDMs indeed train on computationally intractable subproblems compared to their autoregressive counterparts. On the inference front, we show that a suitable strategy for adaptively choosing the token decoding order significantly enhances the capabilities of MDMs, allowing them to sidestep hard subproblems. On logic puzzles like Sudoku, we show that adaptive inference can boost solving accuracy in pretrained MDMs from $<7$\% to $\approx 90$\%, even outperforming ARMs that were explicitly trained via teacher forcing to learn the right order of decoding.

## Metadata
- venue: ICML
- year: 2025
- authors: Jaeyeon Kim, Kulin Shah, Vasilis Kontonis, Sham M. Kakade, Sitan Chen
- arxiv_id: 
- openreview_id: DjJmre5IkP
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7e935b971b9d9395e3cab168c632b7c372545aed.pdf
- published: 2025
- keywords: Discrete Diffusion models, Masked Diffusion Models, Diffusion Models, Learning Theory, Inference-Time Strategy
