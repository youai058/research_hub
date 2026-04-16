---
title: "Scaling Behavior of Discrete Diffusion Language Models"
authors: ["Dimitri von Rütte", "Janis Fluri", "Omead Pooladzandi", "Bernhard Schölkopf", "Thomas Hofmann", "Antonio Orvieto"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "GDYaNzxt9T"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/a94c382b4e0ee2aed315fe68016843402ff22619.pdf"
published: "2026"
categories: []
keywords: ["diffusion", "discrete diffusion", "diffusion language models", "scaling", "scaling laws", "optimal batch size", "critical batch size"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:44+09:00"
---

# Scaling Behavior of Discrete Diffusion Language Models

## Abstract
Modern LLM pre-training consumes vast amounts of compute and training data, making the scaling behavior, or scaling laws, of different models a key distinguishing factor.
Discrete diffusion language models (DLMs) have been proposed as an alternative to autoregressive language models (ALMs).
However, their scaling behavior has not yet been fully explored, with prior work suggesting that they require more data and compute to match the performance of ALMs.

We study the scaling behavior of DLMs on different noise types by smoothly interpolating between masked and uniform diffusion while paying close attention to crucial hyperparameters such as batch size and learning rate.
Our experiments reveal that the scaling behavior of DLMs strongly depends on the noise type and is considerably different from ALMs.
While all noise types converge to similar loss values in compute-bound scaling, we find that uniform diffusion requires more parameters and less data for compute-efficient training compared to masked diffusion, making them a promising candidate in data-constrained training environments.
We scale our uniform diffusion model up to 10B parameters trained for $10^{22}$ FLOPs, confirming the predicted scaling behavior and making it the largest publicly known uniform diffusion model to date.
In the process of deriving the scaling laws, we reformulate the discrete diffusion ELBO in terms of signal-to-noise ratio, closing the gap to continuous diffusion theory and simplifying both theory and implementation.
Training code and models are open-sourced: upon acceptance

## Metadata
- venue: ICLR
- year: 2026
- authors: Dimitri von Rütte, Janis Fluri, Omead Pooladzandi, Bernhard Schölkopf, Thomas Hofmann, Antonio Orvieto
- arxiv_id: 
- openreview_id: GDYaNzxt9T
- anthology_id: 
- pdf_url: https://openreview.net/pdf/a94c382b4e0ee2aed315fe68016843402ff22619.pdf
- published: 2026
- keywords: diffusion, discrete diffusion, diffusion language models, scaling, scaling laws, optimal batch size, critical batch size
