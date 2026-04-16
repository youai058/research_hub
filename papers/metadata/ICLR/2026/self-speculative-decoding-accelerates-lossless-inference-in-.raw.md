---
title: "Self-Speculative Decoding Accelerates Lossless Inference in Any-Order and Any-Subset Autoregressive Models"
authors: ["Gabe Guo", "Stefano Ermon"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "hZnibTOke7"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/488e7b9ab6ec454ae5cf5923df9a163fc5354bf9.pdf"
published: "2026"
categories: []
keywords: ["speculative decoding", "any-order autoregressive models", "diffusion language models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:50+09:00"
---

# Self-Speculative Decoding Accelerates Lossless Inference in Any-Order and Any-Subset Autoregressive Models

## Abstract
In arbitrary-order language models, it is an open question how to sample tokens
in parallel from the correct joint distribution. With discrete diffusion models, the
more tokens they generate in parallel, the less their predicted distributions adhere
to the originally learned data distribution, as they rely on a conditional independence 
assumption that only works with infinitesimally small timesteps. We find
that a different class of models, any-subset autoregressive models (AS-ARMs),
holds the solution. As implied by the name, AS-ARMs can generate tokens in any
order, and in parallel. Moreover, AS-ARMs support parallelized joint probability
density estimation, allowing them to correct their own parallel-generated token
distributions, via our Any-Subset Speculative Decoding (ASSD) algorithm. ASSD
provably enables generation of tokens from the correct joint distribution, with the
number of neural network calls upper bounded by the number of tokens predicted
– notably, previous speculative decoding algorithms lack our efficiency guarantee. 
We empirically verify that ASSD speeds up language generation, without
sacrificing quality. Furthermore, we provide a mathematically justified scheme for
training AS-ARMs for generation, and show that AS-ARMs achieve state-of-the-art
performance among sub-200M parameter models on infilling benchmark tasks,
and nearly match the performance of models 50X larger on code generation. Our
theoretical and empirical results indicate that the once-forgotten AS-ARMs are a
promising direction of language modeling.

## Metadata
- venue: ICLR
- year: 2026
- authors: Gabe Guo, Stefano Ermon
- arxiv_id: 
- openreview_id: hZnibTOke7
- anthology_id: 
- pdf_url: https://openreview.net/pdf/488e7b9ab6ec454ae5cf5923df9a163fc5354bf9.pdf
- published: 2026
- keywords: speculative decoding, any-order autoregressive models, diffusion language models
