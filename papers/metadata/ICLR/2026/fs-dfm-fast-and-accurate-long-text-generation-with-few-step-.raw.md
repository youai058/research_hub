---
title: "FS-DFM: Fast and Accurate Long Text Generation with Few-Step Diffusion Language Models"
authors: ["Amin Karimi Monsefi", "Nikhil Bhendawade", "Manuel Rafael Ciosici", "Dominic Culver", "Yizhe Zhang", "Irina Belousova"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ue1zFeD275"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/b4ad9cdac09e3688612d2014b21cb7d806c29bcf.pdf"
published: "2026"
categories: []
keywords: ["Diffusion language model", "few step generation", "flow matching"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:59+09:00"
---

# FS-DFM: Fast and Accurate Long Text Generation with Few-Step Diffusion Language Models

## Abstract
Autoregressive language models (ARMs) deliver strong likelihoods, but are inherently serial: they generate one token per forward pass, which limits throughput and inflates latency for long sequences. Diffusion Language Models (DLMs) parallelize across positions and thus appear promising for language generation, yet standard discrete diffusion typically needs hundreds to thousands of model evaluations to reach high quality, trading serial depth for iterative breadth. We introduce **FS-DFM**, Few-Step Discrete Flow-Matching. A discrete flow-matching model designed for speed without sacrificing quality. The core idea is simple: make the number of sampling steps an explicit parameter and train the model to be consistent across step budgets, so one big move lands where many small moves would. We pair this with a reliable update rule that moves probability in the right direction without overshooting, and with strong teacher guidance distilled from long-run trajectories. Together, these choices make few-step sampling stable, accurate, and easy to control. On language modeling benchmarks, FS-DFM with 8 sampling steps achieves perplexity parity with a 1\,024-step discrete-flow baseline for generating 1\,024 tokens using a similar-size model, delivering up to 128× faster sampling and corresponding latency/throughput gains.

## Metadata
- venue: ICLR
- year: 2026
- authors: Amin Karimi Monsefi, Nikhil Bhendawade, Manuel Rafael Ciosici, Dominic Culver, Yizhe Zhang, Irina Belousova
- arxiv_id: 
- openreview_id: ue1zFeD275
- anthology_id: 
- pdf_url: https://openreview.net/pdf/b4ad9cdac09e3688612d2014b21cb7d806c29bcf.pdf
- published: 2026
- keywords: Diffusion language model, few step generation, flow matching
