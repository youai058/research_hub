---
title: "Convergence of Score-Based Discrete Diffusion Models: A Discrete-Time Analysis"
authors: ["Zikun Zhang", "Zixiang Chen", "Quanquan Gu"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "pq1WUegkza"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/9f826d0c91a7d9018409b06bc3255c43338dc405.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion model", "Convergence analysis", "Time-discretization", "Discrete score function"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:05+09:00"
---

# Convergence of Score-Based Discrete Diffusion Models: A Discrete-Time Analysis

## Abstract
Diffusion models have achieved great success in generating high-dimensional samples across various applications. While the theoretical guarantees for continuous-state diffusion models have been extensively studied, the convergence analysis of the discrete-state counterparts remains under-explored. In this paper, we study the theoretical aspects of score-based discrete diffusion models under the Continuous Time Markov Chain (CTMC) framework. We introduce a discrete-time sampling algorithm in the general state space $[S]^d$ that utilizes score estimators at predefined time points. We derive convergence bounds for the Kullback-Leibler (KL) divergence and total variation (TV) distance between the generated sample distribution and the data distribution, considering both scenarios with and without early stopping under reasonable assumptions. Notably, our KL divergence bounds are nearly linear in the dimension $d$, aligning with state-of-the-art results for diffusion models. Our convergence analysis employs a Girsanov-based method and establishes key properties of the discrete score function, which are essential for characterizing the discrete-time sampling process.

## Metadata
- venue: ICLR
- year: 2025
- authors: Zikun Zhang, Zixiang Chen, Quanquan Gu
- arxiv_id: 
- openreview_id: pq1WUegkza
- anthology_id: 
- pdf_url: https://openreview.net/pdf/9f826d0c91a7d9018409b06bc3255c43338dc405.pdf
- published: 2025
- keywords: Discrete diffusion model, Convergence analysis, Time-discretization, Discrete score function
