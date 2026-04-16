---
title: "Accelerating Diffusion LLMs via Adaptive Parallel Decoding"
authors: ["Daniel Mingyi Israel", "Guy Van den Broeck", "Aditya Grover"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "spotlight"
arxiv_id: ""
openreview_id: "xwqTt26NJf"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/598ea86df6f94c4e13ef03da44b681605dacb6ea.pdf"
published: "2025"
categories: []
keywords: ["LLM", "discrete diffusion", "autoregression", "sequential", "fast", "throughput", "speculative decoding"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:12+09:00"
---

# Accelerating Diffusion LLMs via Adaptive Parallel Decoding

## Abstract
The generation speed of LLMs are bottlenecked by autoregressive decoding, where tokens are predicted sequentially one by one. Alternatively, diffusion large language models (dLLMs) theoretically allow for parallel token generation, but in practice struggle to achieve the speed of autoregressive models without significantly sacrificing quality. We therefore introduce adaptive parallel decoding (APD), a novel method that dynamically adjusts the number of tokens sampled in parallel. We achieve this by defining a multiplicative mixture between the dLLM marginal probabilities and the joint probability of sequences under a small auxiliary autoregressive model. This inverts the standard setup of speculative decoding, where the goal is to sample from a large autoregressive verifier by drafting from a smaller model. We further optimize APD by enabling KV caching and limiting the size of the masked input. Altogether, our method puts forward three tunable parameters to flexibly tradeoff throughput and quality. We show that APD provides markedly higher throughput with minimal quality degradations on downstream benchmarks.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Daniel Mingyi Israel, Guy Van den Broeck, Aditya Grover
- arxiv_id: 
- openreview_id: xwqTt26NJf
- anthology_id: 
- pdf_url: https://openreview.net/pdf/598ea86df6f94c4e13ef03da44b681605dacb6ea.pdf
- published: 2025
- keywords: LLM, discrete diffusion, autoregression, sequential, fast, throughput, speculative decoding
