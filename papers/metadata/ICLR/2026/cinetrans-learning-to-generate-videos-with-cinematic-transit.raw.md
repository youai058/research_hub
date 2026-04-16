---
title: "CineTrans: Learning to Generate Videos with Cinematic Transitions via Masked Diffusion Models"
authors: ["Xiaoxue Wu", "Bingjie Gao", "Yu Qiao", "Yaohui Wang", "Xinyuan Chen"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "955hVLJdfP"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/1df46d8cedd8a0bdad03a473b17934cd8442a2b6.pdf"
published: "2026"
categories: []
keywords: ["multi-shot video generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:00+09:00"
---

# CineTrans: Learning to Generate Videos with Cinematic Transitions via Masked Diffusion Models

## Abstract
Despite significant advances in video synthesis, research into multi-shot video generation remains in its infancy. Even with scaled-up models and massive datasets, the shot transition capabilities remain rudimentary and unstable, largely confining generated videos to single-shot sequences. In this work, we introduce CineTrans, a novel framework for generating coherent multi-shot videos with cinematic, film-style transitions. To facilitate insights into the film editing style, we construct a multi-shot video-text dataset Cine250K with detailed shot annotations. Furthermore, our analysis of existing video diffusion models uncovers a correspondence between attention maps in the diffusion model and shot boundaries, which we leverage to design a mask-based control mechanism that enables transitions at arbitrary positions and transfers effectively in a training-free setting. After fine-tuning on our dataset with the mask mechanism, CineTrans produces cinematic multi-shot sequences while adhering to the film editing style, avoiding unstable transitions or naive concatenations. Finally, we propose specialized evaluation metrics for transition control, temporal consistency and overall quality, and demonstrate through extensive experiments that CineTrans significantly outperforms existing baselines across all criteria.

## Metadata
- venue: ICLR
- year: 2026
- authors: Xiaoxue Wu, Bingjie Gao, Yu Qiao, Yaohui Wang, Xinyuan Chen
- arxiv_id: 
- openreview_id: 955hVLJdfP
- anthology_id: 
- pdf_url: https://openreview.net/pdf/1df46d8cedd8a0bdad03a473b17934cd8442a2b6.pdf
- published: 2026
- keywords: multi-shot video generation
