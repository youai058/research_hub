---
title: "Self-Speculative Masked Diffusions"
authors: ["Andrew Campbell", "Valentin De Bortoli", "Jiaxin Shi", "Arnaud Doucet"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ogMTEtHO6M"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e4623913897ec42500d75c642a9faa47b9a39720.pdf"
published: "2026"
categories: []
keywords: ["mask diffusion", "generative models", "speculative decoding", "speculative sampling", "LLM"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:52+09:00"
---

# Self-Speculative Masked Diffusions

## Abstract
We present self-speculative masked diffusions, a new class of masked diffusion generative models for discrete data that require significantly fewer function evaluations to generate samples. Standard masked diffusion models predict factorized logits over currently masked positions. A number of masked positions are then sampled, however, the factorization approximation means that sampling too many positions in one go leads to poor sample quality. As a result, many simulation steps and therefore neural network function evaluations are required to generate high-quality data. We reduce the computational burden by generating \emph{non-factorized} predictions over masked positions. This is achieved by modifying the final transformer attention mask from non-causal to causal, enabling draft token generation and parallel validation via a novel, model-integrated speculative sampling mechanism. This results in a non-factorized predictive distribution over masked positions in a single forward pass. We apply our method to GPT2 scale text modelling and protein sequence generation, finding that we can achieve a ~2x reduction in the required number of network forward passes relative to standard masked diffusion models.

## Metadata
- venue: ICLR
- year: 2026
- authors: Andrew Campbell, Valentin De Bortoli, Jiaxin Shi, Arnaud Doucet
- arxiv_id: 
- openreview_id: ogMTEtHO6M
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e4623913897ec42500d75c642a9faa47b9a39720.pdf
- published: 2026
- keywords: mask diffusion, generative models, speculative decoding, speculative sampling, LLM
