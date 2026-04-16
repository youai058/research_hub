---
title: "Retrieval Augmented Zero-Shot Enzyme Generation for Specified Substrate"
authors: ["Jiahe Du", "Kaixiong Zhou", "Xinyu Hong", "Zhaozhuo Xu", "Jinbo Xu", "Xiao Huang"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "MPhyCn8BcU"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/02296ad363ebe920af69a747ba2ac00132c4e706.pdf"
published: "2025"
categories: []
keywords: ["Enzyme design", "Diffusion model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:24+09:00"
---

# Retrieval Augmented Zero-Shot Enzyme Generation for Specified Substrate

## Abstract
Generating novel enzymes for target molecules in zero-shot scenarios is a fundamental challenge in biomaterial synthesis and chemical production. Without known enzymes for a target molecule, training generative models becomes difficult due to the lack of direct supervision. To address this, we propose a retrieval-augmented generation method that uses existing enzyme-substrate data to guide enzyme design. Our method retrieves enzymes with substrates that share structural similarities with the target molecule, leveraging functional similarities in catalytic activity. Since none of the retrieved enzymes directly catalyze the target molecule, we use a conditioned discrete diffusion model to generate new enzymes based on the retrieved examples. An enzyme-substrate relationship classifier guides the generation process to ensure optimal protein sequence distributions. We evaluate our model on enzyme design tasks with diverse real-world substrates and show that it outperforms existing protein generation methods in catalytic capability, foldability, and docking accuracy. Additionally, we define the zero-shot substrate-specified enzyme generation task and introduce a dataset with evaluation benchmarks.

## Metadata
- venue: ICML
- year: 2025
- authors: Jiahe Du, Kaixiong Zhou, Xinyu Hong, Zhaozhuo Xu, Jinbo Xu, Xiao Huang
- arxiv_id: 
- openreview_id: MPhyCn8BcU
- anthology_id: 
- pdf_url: https://openreview.net/pdf/02296ad363ebe920af69a747ba2ac00132c4e706.pdf
- published: 2025
- keywords: Enzyme design, Diffusion model
