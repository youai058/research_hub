---
title: "Planned Diffusion"
authors: ["Daniel Mingyi Israel", "Tian Jin", "Ellie Y Cheng", "Guy Van den Broeck", "Aditya Grover", "Suvinay Subramanian", "Michael Carbin"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "wZN8debH4W"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/8076386fa0a5a42b1b955224a65931c7dce3a960.pdf"
published: "2026"
categories: []
keywords: ["diffusion", "LLM", "parallel generation", "fast inference", "autoregressive", "planning", "hybrid model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:49+09:00"
---

# Planned Diffusion

## Abstract
Most existing large language models are autoregressive: they generate text one token at a time, and cannot decode any new tokens until they have decoded every token before it.
Discrete diffusion language models offer a promising alternative by generating multiple tokens in parallel, but sampling from them requires a _denoising order_, the strategy for deciding which tokens to decode at each step.
Determining the right denoising order is difficult, and existing approaches use heuristics that create a steep trade-off between quality and latency.
We propose _planned diffusion_, a system that trains the model to determine its own denoising order.
Planned diffusion uses a single model that transitions between autoregressive and diffusion-based generation: first, the model autoregressively generates a plan that partitions the response into semantically independent chunks, defining a denoising order that parallelizes sampling across chunks; second, the model executes this plan via diffusion denoising.
On AlpacaEval, a suite of 805 instruction-following prompts, planned diffusion achieves Pareto-optimal trade-off between quality and latency, achieving 1.27x to 1.81x speedup over autoregressive generation with only 0.87\% to 5.4\% drop in win rate.
Our empirical results show that planned diffusion exhibits superior performance scaling on downstream tasks compared to autoregressive baselines while offering the runtime flexibility to precisely navigate the quality-latency trade-off.

## Metadata
- venue: ICLR
- year: 2026
- authors: Daniel Mingyi Israel, Tian Jin, Ellie Y Cheng, Guy Van den Broeck, Aditya Grover, Suvinay Subramanian, Michael Carbin
- arxiv_id: 
- openreview_id: wZN8debH4W
- anthology_id: 
- pdf_url: https://openreview.net/pdf/8076386fa0a5a42b1b955224a65931c7dce3a960.pdf
- published: 2026
- keywords: diffusion, LLM, parallel generation, fast inference, autoregressive, planning, hybrid model
