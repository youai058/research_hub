---
title: "Native Adaptive Solution Expansion for Diffusion-based Combinatorial Optimization"
authors: ["Yu Wang", "Yang Li", "Jiale Ma", "Junchi Yan", "Yi Chang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "084SvT55yk"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/31c3c4efe4957657fd66442fa96949c8a439fd49.pdf"
published: "2026"
categories: []
keywords: ["mask diffusion model", "neural combinatorial optimization"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:00+09:00"
---

# Native Adaptive Solution Expansion for Diffusion-based Combinatorial Optimization

## Abstract
One central challenge in Neural Combinatorial Optimization (NCO) is handling hard constraints efficiently. Beyond the two classic paradigms, i.e., Local Construction (LC), which sequentially builds feasible solutions but scales poorly, and Global Prediction (GP), which produces one-shot heatmaps yet struggles with constraint conflicts, the recently proposed Adaptive Expansion (AE) shares the advantages of both by progressively growing partial solutions with instance-wise global awareness.
However, existing realizations bolt AE onto external GP predictors, so their solution quality is bounded by the backbone and their inference cost scales with repeated global calls.
In this paper, we fundamentally rethink adaptive expansion and make it native to a generative model, acting as its intrinsic decoding principle  rather than an external wrapper.
We propose NEXCO, a CO-specific masked diffusion framework that turns adaptive expansion into the model’s own iterative unmasking process.
Specifically, it involves a solution-expansion training procedure with a time-agnostic GNN denoiser, which learns diffusion trajectories between fully masked solutions and ground-truth solutions.
With the trained time-agnostic denoiser, we introduce a novel solution expansion scheme at the solving stage, enabling adaptive control over the intermediate solution states. 
It is achieved by constructing candidate sets according to confidence scores and applying feasibility projection to expand the solution while respecting constraints. 
In this way, ``adaptive" is not an afterthought but the decoding itself: intermediate diffusion states are meaningful partial solutions and progress is instance-adaptive rather than schedule-bound.
Extensive experiments on representative CO problems show that NEXCO achieves approximately 50\% improvement in solution quality and up to $4\times$ faster inference compared to prior state-of-the-art solvers.

## Metadata
- venue: ICLR
- year: 2026
- authors: Yu Wang, Yang Li, Jiale Ma, Junchi Yan, Yi Chang
- arxiv_id: 
- openreview_id: 084SvT55yk
- anthology_id: 
- pdf_url: https://openreview.net/pdf/31c3c4efe4957657fd66442fa96949c8a439fd49.pdf
- published: 2026
- keywords: mask diffusion model, neural combinatorial optimization
