---
title: "SPMDM: Enhancing Masked Diffusion Models through Simplifying Sampling Path"
authors: ["Yichen Zhu", "Weiyu Chen", "James Kwok", "Zhou Zhao"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "HkumwkgqJo"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/cff64f084efe22840de1befbd6753952d83a6ded.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion", "generative modeling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:15+09:00"
---

# SPMDM: Enhancing Masked Diffusion Models through Simplifying Sampling Path

## Abstract
Autoregressive models (ARMs) show strong capabilities in many domains but face challenges with planning and complex reasoning due to their sequential generation. Masked diffusion models (MDMs) address these issues by enabling controllable, any-order, and parallel generation but encounter training difficulties as token prediction complexity varies with unmasked token positions. This work identifies two key characteristics of efficient MDM sampling paths: prioritizing tokens near unmasked ones and generating subsequence earlier in reasoning. We propose the Simple Path Masked Diffusion Model (SPMDM), which partitions sequences into fixed-length, non-overlapping subsequences and applies varying noise scales to learn token-level and cross-subsequence dependencies. Experiments on synthetic data and tasks like Countdown and Sudoku show SPMDM captures structural rules effectively, significantly outperforming existing MDMs and ARMs, with competitive results on broader reasoning benchmarks.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yichen Zhu, Weiyu Chen, James Kwok, Zhou Zhao
- arxiv_id: 
- openreview_id: HkumwkgqJo
- anthology_id: 
- pdf_url: https://openreview.net/pdf/cff64f084efe22840de1befbd6753952d83a6ded.pdf
- published: 2025
- keywords: discrete diffusion, generative modeling
