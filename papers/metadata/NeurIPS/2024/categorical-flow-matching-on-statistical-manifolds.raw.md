---
title: "Categorical Flow Matching on Statistical Manifolds"
authors: ["Chaoran Cheng", "Jiahan Li", "Jian Peng", "Ge Liu"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "5fybcQZ0g4"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/94f38d25b8f50cb09dae37364663ffb40756ceb4.pdf"
published: "2024"
categories: []
keywords: ["Generative Model", "Flow Matching", "Statistical Manifold"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:33+09:00"
---

# Categorical Flow Matching on Statistical Manifolds

## Abstract
We introduce Statistical Flow Matching (SFM), a novel and mathematically rigorous flow-matching framework on the manifold of parameterized probability measures inspired by the results from information geometry. We demonstrate the effectiveness of our method on the discrete generation problem by instantiating SFM on the manifold of categorical distributions whose geometric properties remain unexplored in previous discrete generative models. Utilizing the Fisher information metric, we equip the manifold with a Riemannian structure whose intrinsic geometries are effectively leveraged by following the shortest paths of geodesics. We develop an efficient training and sampling algorithm that overcomes numerical stability issues with a diffeomorphism between manifolds. Our distinctive geometric perspective of statistical manifolds allows us to apply optimal transport during training and interpret SFM as following the steepest direction of the natural gradient. Unlike previous models that rely on variational bounds for likelihood estimation, SFM enjoys the exact likelihood calculation for arbitrary probability measures. We manifest that SFM can learn more complex patterns on the statistical manifold where existing models often fail due to strong prior assumptions. Comprehensive experiments on real-world generative tasks ranging from image, text to biological domains further demonstrate that SFM achieves higher sampling quality and likelihood than other discrete diffusion or flow-based models.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Chaoran Cheng, Jiahan Li, Jian Peng, Ge Liu
- arxiv_id: 
- openreview_id: 5fybcQZ0g4
- anthology_id: 
- pdf_url: https://openreview.net/pdf/94f38d25b8f50cb09dae37364663ffb40756ceb4.pdf
- published: 2024
- keywords: Generative Model, Flow Matching, Statistical Manifold
