---
title: "Dirichlet Flow Matching with Applications to DNA Sequence Design"
authors: ["Hannes Stark", "Bowen Jing", "Chenyu Wang", "Gabriele Corso", "Bonnie Berger", "Regina Barzilay", "Tommi Jaakkola"]
venue: "ICML"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "syXFAVqx85"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/ba5ce5698d2abcfd04ec61c39ac3843cbde457e3.pdf"
published: "2024"
categories: []
keywords: []
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:36+09:00"
---

# Dirichlet Flow Matching with Applications to DNA Sequence Design

## Abstract
Discrete diffusion or flow models could enable faster and more controllable sequence generation than autoregressive models. We show that naive linear flow matching on the simplex is insufficient toward this goal since it suffers from discontinuities in the training target and further pathologies. To overcome this, we develop Dirichlet flow matching on the simplex based on mixtures of Dirichlet distributions as probability paths. In this framework, we derive a connection between the mixtures' scores and the flow's vector field that allows for classifier and classifier-free guidance. Further, we provide distilled Dirichlet flow matching, which enables one-step sequence generation with minimal performance hits, resulting in $O(L)$ speedups compared to autoregressive models. On complex DNA sequence generation tasks, we demonstrate superior performance compared to all baselines in distributional metrics and in achieving desired design targets for generated sequences. Finally, we show that our classifier-free guidance approach improves unconditional generation and is effective for generating DNA that satisfies design targets.

## Metadata
- venue: ICML
- year: 2024
- authors: Hannes Stark, Bowen Jing, Chenyu Wang, Gabriele Corso, Bonnie Berger, Regina Barzilay, Tommi Jaakkola
- arxiv_id: 
- openreview_id: syXFAVqx85
- anthology_id: 
- pdf_url: https://openreview.net/pdf/ba5ce5698d2abcfd04ec61c39ac3843cbde457e3.pdf
- published: 2024
