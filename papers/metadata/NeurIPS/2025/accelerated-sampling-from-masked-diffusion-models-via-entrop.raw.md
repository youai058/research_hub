---
title: "Accelerated Sampling from Masked Diffusion Models via Entropy Bounded Unmasking"
authors: ["Heli Ben-Hamu", "Itai Gat", "Daniel Severo", "Niklas Nolte", "Brian Karrer"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "WBcBhT1NKO"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e22efffe355a651011055ae2f067db1b18341d32.pdf"
published: "2025"
categories: []
keywords: ["Diffusion Language Models", "Efficiency", "Sampling", "Masked Diffusion Models", "Discrete Flow Models", "Reasoning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:17+09:00"
---

# Accelerated Sampling from Masked Diffusion Models via Entropy Bounded Unmasking

## Abstract
Recent masked diffusion models (MDMs) have shown competitive performance compared to autoregressive models (ARMs) for language modeling. While most literature has focused on performance enhancing sampling procedures, efficient sampling from MDMs has been scarcely explored. We make the observation that often a given sequence of partially masked tokens determines the values of multiple unknown tokens deterministically, meaning that a single prediction of a masked model holds additional information  unused by standard sampling procedures.
  Based on this observation, we introduce *EB-Sampler*, a simple drop-in replacement for existing samplers, utilizing an **E**ntropy **B**ounded unmasking procedure that dynamically unmasks multiple tokens in one function evaluation with predefined approximate error tolerance. We formulate the EB-Sampler as part of a broad family of adaptive samplers for which we provide an error analysis that motivates our algorithmic choices. EB-Sampler accelerates sampling from current state of the art MDMs by roughly 2-3x on standard coding and math reasoning benchmarks without loss in performance. We also validate the same procedure works well on smaller reasoning tasks including maze navigation and sudoku, tasks ARMs often struggle with.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Heli Ben-Hamu, Itai Gat, Daniel Severo, Niklas Nolte, Brian Karrer
- arxiv_id: 
- openreview_id: WBcBhT1NKO
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e22efffe355a651011055ae2f067db1b18341d32.pdf
- published: 2025
- keywords: Diffusion Language Models, Efficiency, Sampling, Masked Diffusion Models, Discrete Flow Models, Reasoning
