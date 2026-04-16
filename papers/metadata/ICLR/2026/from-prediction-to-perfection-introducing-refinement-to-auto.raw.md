---
title: "From Prediction to Perfection: Introducing Refinement to Autoregressive Image Generation"
authors: ["Cheng Cheng", "Lin Song", "Di An", "Yicheng Xiao", "Xuchong Zhang", "Hongbin Sun", "Ying Shan"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "B41gsMOD26"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e7d1e9eb16185d76854c2bbcc1cad2c374fb3350.pdf"
published: "2026"
categories: []
keywords: ["Auto-Regressive Image Generation", "Discrete Diffusion"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:58+09:00"
---

# From Prediction to Perfection: Introducing Refinement to Autoregressive Image Generation

## Abstract
Autoregressive (AR) models have emerged as a powerful framework for image generation, yet they remain bound by a fundamental limitation: once a prediction is made, it cannot be revised. Each step marches forward in a strict left-to-right sequence, causing small errors to accumulate and compromise the final image. In this work, we reimagine this process with TensorAR, a decoder-only AR model that shifts from predicting discrete tokens to predicting overlapping tensor windows. This simple change transforms image synthesis into a process of next-tensor prediction, enabling the model to refine earlier outputs while preserving the causal structure that defines autoregression. To guard against information leakage during training, we introduce a discrete tensor noising mechanism inspired by discrete diffusion theory, which injects categorical noise into input tensors. TensorAR is designed to be plug-and-play: unlike masked AR methods, it requires no architectural modifications, and unlike autoregressive diffusion, it preserves the familiar AR training paradigm. We evaluate TensorAR across both class-to-image and text-to-image tasks, showing consistent gains in generation quality and instruction-following ability, while achieving a superior balance between quality and latency. In doing so, TensorAR offers a new path forward for autoregressive generation---one where predictions are not just produced, but continually refined.

## Metadata
- venue: ICLR
- year: 2026
- authors: Cheng Cheng, Lin Song, Di An, Yicheng Xiao, Xuchong Zhang, Hongbin Sun, Ying Shan
- arxiv_id: 
- openreview_id: B41gsMOD26
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e7d1e9eb16185d76854c2bbcc1cad2c374fb3350.pdf
- published: 2026
- keywords: Auto-Regressive Image Generation, Discrete Diffusion
