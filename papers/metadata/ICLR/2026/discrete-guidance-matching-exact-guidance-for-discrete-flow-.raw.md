---
title: "Discrete Guidance Matching: Exact Guidance for Discrete Flow Matching"
authors: ["Zhengyan Wan", "Yidong Ouyang", "Liyan Xie", "Fang Fang", "Hongyuan Zha", "Guang Cheng"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "N1RYhOg6ib"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/fa3cf580a2dafc92adbe663240d7dc0d83943510.pdf"
published: "2026"
categories: []
keywords: ["Discrete Flow Matching", "Guidance", "Posterior Sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:53+09:00"
---

# Discrete Guidance Matching: Exact Guidance for Discrete Flow Matching

## Abstract
Guidance provides a simple and effective framework for posterior sampling by steering the generation process towards the desired distribution. When modeling discrete data, existing approaches mostly focus on guidance with the first-order approximation to improve the sampling efficiency. However, such an approximation is inappropriate in discrete state spaces since the approximation error could be large. A novel guidance framework for discrete data is proposed to address this problem: we derive the exact transition rate for the desired distribution given a learned discrete flow matching model, leading to guidance that only requires a single forward pass in each sampling step, significantly improving efficiency. This unified novel framework is general enough, encompassing existing guidance methods as special cases, and it can also be seamlessly applied to the masked diffusion model. We demonstrate the effectiveness of our proposed guidance on energy-guided simulations and preference alignment on text-to-image generation and multimodal understanding tasks.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zhengyan Wan, Yidong Ouyang, Liyan Xie, Fang Fang, Hongyuan Zha, Guang Cheng
- arxiv_id: 
- openreview_id: N1RYhOg6ib
- anthology_id: 
- pdf_url: https://openreview.net/pdf/fa3cf580a2dafc92adbe663240d7dc0d83943510.pdf
- published: 2026
- keywords: Discrete Flow Matching, Guidance, Posterior Sampling
