---
title: "Simple and Critical Iterative Denoising: A Recasting of Discrete Diffusion in Graph Generation"
authors: ["Yoann Boget"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "kPTW6hGrJy"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/a9b8f2e74a46ed94d3a99948a07d7cfaf4a9000e.pdf"
published: "2025"
categories: []
keywords: ["Graph", "molecules", "generation", "discrete", "diffusion", "denoising", "flow", "matching", "generative", "compouding", "errors", "iterative", "critic", "critical"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:24+09:00"
---

# Simple and Critical Iterative Denoising: A Recasting of Discrete Diffusion in Graph Generation

## Abstract
Discrete Diffusion and Flow Matching models have significantly advanced generative modeling for discrete structures, including graphs. However, the dependencies of the noisy distributions across time of these models lead to error accumulation and propagation during the reverse denoising process—a phenomenon known as \emph{compounding denoising errors}. To address this problem, we propose a novel framework called \emph{Simple Iterative Denoising}, which simplifies discrete diffusion and circumvents the issue by removing dependencies on previous intermediate states in the noising process. 
Additionally, we enhance our model by incorporating a \emph{Critic}, which during generation selectively retains or corrupts elements in an instance based on their likelihood under the data distribution. 
Our empirical evaluations demonstrate that the proposed method significantly outperforms existing discrete diffusion baselines in graph generation tasks.

## Metadata
- venue: ICML
- year: 2025
- authors: Yoann Boget
- arxiv_id: 
- openreview_id: kPTW6hGrJy
- anthology_id: 
- pdf_url: https://openreview.net/pdf/a9b8f2e74a46ed94d3a99948a07d7cfaf4a9000e.pdf
- published: 2025
- keywords: Graph, molecules, generation, discrete, diffusion, denoising, flow, matching, generative, compouding, errors, iterative, critic, critical
