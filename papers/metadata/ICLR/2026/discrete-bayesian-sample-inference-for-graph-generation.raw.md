---
title: "Discrete Bayesian Sample Inference for Graph Generation"
authors: ["Ole Petersen", "Marcel Kollovieh", "Marten Lienen", "Stephan Günnemann"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "py2NPbAdvH"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/c595182bda263a64e7a550345a792497956d93c3.pdf"
published: "2026"
categories: []
keywords: ["generative models", "graph generation", "diffusion models", "bayesian flow networks", "bayesian sample inference", "molecule generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:48+09:00"
---

# Discrete Bayesian Sample Inference for Graph Generation

## Abstract
Generating graph-structured data is crucial in applications such as molecular generation, knowledge graphs, and network analysis. However, their discrete, unordered nature makes them difficult for traditional generative models, leading to the rise of discrete diffusion and flow matching models. In this work, we introduce GraphBSI, a novel one-shot graph generative model based on Bayesian Sample Inference (BSI). Instead of evolving samples directly, GraphBSI iteratively refines a belief over graphs in the continuous space of distribution parameters, naturally handling discrete structures. Further, we state BSI as a stochastic differential equation (SDE) and derive a noise-controlled family of SDEs that preserves the marginal distributions via an approximation of the score function. Our theoretical analysis further reveals the connection to Bayesian Flow Networks and Diffusion models. Finally, in our empirical evaluation, we demonstrate state-of-the-art performance on molecular and synthetic graph generation, outperforming existing one-shot graph generative models on the standard benchmarks Moses and GuacaMol.

## Metadata
- venue: ICLR
- year: 2026
- authors: Ole Petersen, Marcel Kollovieh, Marten Lienen, Stephan Günnemann
- arxiv_id: 
- openreview_id: py2NPbAdvH
- anthology_id: 
- pdf_url: https://openreview.net/pdf/c595182bda263a64e7a550345a792497956d93c3.pdf
- published: 2026
- keywords: generative models, graph generation, diffusion models, bayesian flow networks, bayesian sample inference, molecule generation
