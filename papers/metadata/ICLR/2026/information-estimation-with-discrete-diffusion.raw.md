---
title: "Information Estimation with Discrete Diffusion"
authors: ["Alberto Foresti", "Giulio Franzese", "Pietro Michiardi"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "m18MXVdrV9"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/0933f8abe2ddc1ab4840f11a5fbb9c74492d0575.pdf"
published: "2026"
categories: []
keywords: ["Information Theory", "Deep Learning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:56+09:00"
---

# Information Estimation with Discrete Diffusion

## Abstract
Information-theoretic measures, such as Mutual Information (MI), play a crucial role in understanding non-linear relationships between random variables and are widely used across scientific disciplines. Yet, their use on real-world discrete data remains challenging. Existing methods typically rely on embedding discrete data into a continuous space and apply neural estimators originally designed for continuous distributions. This process requires careful engineering for both the embedding model and estimator architecture, but suffers from issues related to high data dimensionality. In this work, we introduce InfoSEDD, a discrete diffusion–based approach that bridges information-theoretic estimation and generative modeling such that they can be used to compute Kullback–Leibler divergences. Backed by Continuous Time Markov Chains theory principles, the design of InfoSEDD is lightweight and scalable and allows seamless integration with pretrained models. 
We showcase the versatility of our approach through applications on motif discovery in genetic promoter data, semantic-aware model selection in text summarization, and entropy estimation in Ising models.
Finally, we construct consistency tests on real-world textual and genomics data. Our experiments demonstrate that InfoSEDD outperforms alternatives that rely on the ''embedding trick''. Our results position InfoSEDD as a robust and scalable tool for information-theoretic analysis of discrete data.

## Metadata
- venue: ICLR
- year: 2026
- authors: Alberto Foresti, Giulio Franzese, Pietro Michiardi
- arxiv_id: 
- openreview_id: m18MXVdrV9
- anthology_id: 
- pdf_url: https://openreview.net/pdf/0933f8abe2ddc1ab4840f11a5fbb9c74492d0575.pdf
- published: 2026
- keywords: Information Theory, Deep Learning
