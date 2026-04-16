---
title: "A Joint Diffusion Model with Pre-Trained Priors for RNA Sequence-Structure Co-Design"
authors: ["Xiner Li", "Masatoshi Uehara", "Xingyu Su", "Gabriele Scalia", "Shuiwang Ji"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "cpc63YrVWN"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f95ab4b7831053572664030951cf9d3647e8abb2.pdf"
published: "2026"
categories: []
keywords: ["RNA design", "Diffusion models", "Generative models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:45+09:00"
---

# A Joint Diffusion Model with Pre-Trained Priors for RNA Sequence-Structure Co-Design

## Abstract
RNA molecules underlie regulation, catalysis, and therapeutics in biological systems, yet de novo RNA design remains difficult with the tight and highly non-linear sequence-structure coupling. 
The RNA sequence-structure co-design problem generates nucleotide sequences and 3D conformations jointly, which is challenging due to RNA’s conformational flexibility, non-canonical base pairing, and the scarcity of 3D data. 
We introduce a joint generative framework that embeds RoseTTAFold2NA as the denoiser into a dual diffusion model, injecting rich cross-molecular priors while enabling sample-efficient learning from limited RNA data. Our method couples a discrete diffusion process for sequences with an $SE(3)$-equivariant diffusion for rigid-frame translations and rotations over all-atom coordinates. The architecture supports flexible conditioning,
and is further enhanced at inference via lightweight RL techniques that optimize task-aligned rewards. 
Across de novo RNA design as well as complex and protein-conditioned design tasks, our approach yields high self-consistency and confidence scores, improving over recent diffusion/flow baselines trained from scratch. Results demonstrate that leveraging pre-trained structural priors within a joint diffusion framework is a powerful paradigm for RNA design under data scarcity, enabling high-fidelity generation of standalone RNAs and functional RNA-protein interfaces.

## Metadata
- venue: ICLR
- year: 2026
- authors: Xiner Li, Masatoshi Uehara, Xingyu Su, Gabriele Scalia, Shuiwang Ji
- arxiv_id: 
- openreview_id: cpc63YrVWN
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f95ab4b7831053572664030951cf9d3647e8abb2.pdf
- published: 2026
- keywords: RNA design, Diffusion models, Generative models
