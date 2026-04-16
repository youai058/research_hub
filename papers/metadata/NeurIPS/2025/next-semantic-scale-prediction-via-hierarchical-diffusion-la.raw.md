---
title: "Next Semantic Scale Prediction via Hierarchical Diffusion Language Models"
authors: ["Cai Zhou", "Chenyu Wang", "Dinghuai Zhang", "Shangyuan Tong", "Yifei Wang", "Stephen Bates", "Tommi Jaakkola"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "kUzBGEuu7w"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/6480dca460debf33acab9a7694612f63035f6c20.pdf"
published: "2025"
categories: []
keywords: ["Discrete Diffusion Model", "Theory for Discrete Diffusion", "Diffusion Language Modeling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:13+09:00"
---

# Next Semantic Scale Prediction via Hierarchical Diffusion Language Models

## Abstract
In this paper we introduce Hierarchical Diffusion Language Models (HDLM) -- a novel family of discrete diffusion models for language modeling. HDLM builds on a hierarchical vocabulary where low-level tokens with detailed semantics are surjectively mapped to high-level tokens with coarse-grained meanings. In the forward process, each token is independently perturbed to its higher-level ancestor with more abstract semantics according to the scheduler, while in the reverse process the model progressively predicts the next, more detailed semantics. Taken together, HDLM provides a general time-varying next semantic scale prediction process for language modeling. We derive closed-form expressions for the diffusion Evidence Lower Bound (ELBO), and show that HDLM can be implemented in a flexible manner while including the existing MDLM as a special case. We also propose practical training techniques based on the insights. Extensive text generation experiments validate the effectiveness of HDLM, which demonstrates consistently lower validation and generative perplexity than baselines.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Cai Zhou, Chenyu Wang, Dinghuai Zhang, Shangyuan Tong, Yifei Wang, Stephen Bates, Tommi Jaakkola
- arxiv_id: 
- openreview_id: kUzBGEuu7w
- anthology_id: 
- pdf_url: https://openreview.net/pdf/6480dca460debf33acab9a7694612f63035f6c20.pdf
- published: 2025
- keywords: Discrete Diffusion Model, Theory for Discrete Diffusion, Diffusion Language Modeling
