---
title: "MMaDA-Parallel: Multimodal Large Diffusion Language Models for Thinking-Aware Editing and Generation"
authors: ["Ye Tian", "Ling Yang", "JiongFan Yang", "Anran Wang", "Yu Tian", "Jiani zheng", "Haochen Wang", "Zhiyang Teng", "Zhuochen Wang", "Yinjie Wang", "Yunhai Tong", "Mengdi Wang", "Xiangtai Li"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "mkQAd11ovn"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/54d56ce77c363adaa6bc0ddf9be48b519da718f6.pdf"
published: "2026"
categories: []
keywords: ["generation", "multimodal diffusion language model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:59+09:00"
---

# MMaDA-Parallel: Multimodal Large Diffusion Language Models for Thinking-Aware Editing and Generation

## Abstract
While thinking-aware generation aims to improve performance on complex tasks, we identify a critical failure mode where existing sequential, autoregressive approaches can paradoxically degrade performance due to error propagation. 
To systematically analyze this issue, we propose ParaBench, a new benchmark designed to evaluate both text and image output modalities. Our analysis using ParaBench reveals that this performance degradation is strongly correlated with poor alignment between the generated reasoning and the final image.
To resolve this, we propose a parallel multimodal diffusion framework, MMaDA-Parallel, that enables continuous, bidirectional interaction between text and images throughout the entire denoising trajectory. MMaDA-Parallel is trained with supervised finetuning and then further optimized by Parallel Reinforcement Learning (ParaRL), a novel strategy that applies semantic rewards along the trajectory to enforce cross-modal consistency. Experiments validate that our model significantly improves cross-modal alignment and semantic consistency, achieving a 6.9\% improvement in Output Alignment on ParaBench compared to the state-of-the-art model, Bagel, establishing a more robust paradigm for thinking-aware image synthesis.

## Metadata
- venue: ICLR
- year: 2026
- authors: Ye Tian, Ling Yang, JiongFan Yang, Anran Wang, Yu Tian, Jiani zheng, Haochen Wang, Zhiyang Teng, Zhuochen Wang, Yinjie Wang, Yunhai Tong, Mengdi Wang, Xiangtai Li
- arxiv_id: 
- openreview_id: mkQAd11ovn
- anthology_id: 
- pdf_url: https://openreview.net/pdf/54d56ce77c363adaa6bc0ddf9be48b519da718f6.pdf
- published: 2026
- keywords: generation, multimodal diffusion language model
