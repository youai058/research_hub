---
title: "Learning an Actionable Discrete Diffusion Policy via Large-Scale Actionless Video Pre-Training"
authors: ["Haoran He", "Chenjia Bai", "Ling Pan", "Weinan Zhang", "Bin Zhao", "Xuelong Li"]
venue: "NeurIPS"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Q7s8mFWqsx"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/27d1f274745ac6699344ffdee0a03b2011997c97.pdf"
published: "2024"
categories: []
keywords: ["Imitation Learning", "Actionless Video Pre-Training", "Video-Based Policy Learning", "Discrete Diffusion"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:32+09:00"
---

# Learning an Actionable Discrete Diffusion Policy via Large-Scale Actionless Video Pre-Training

## Abstract
Learning a generalist embodied agent capable of completing multiple tasks poses challenges, primarily stemming from the scarcity of action-labeled robotic datasets. In contrast, a vast amount of human videos exist, capturing intricate tasks and interactions with the physical world. Promising prospects arise for utilizing actionless human videos for pre-training and transferring the knowledge to facilitate robot policy learning through limited robot demonstrations. However, it remains a challenge due to the domain gap between humans and robots. Moreover, it is difficult to extract useful information representing the dynamic world from human videos, because of its noisy and multimodal data structure. In this paper, we introduce a novel framework to tackle these challenges, which leverages a unified discrete diffusion to combine generative pre-training on human videos and policy fine-tuning on a small number of action-labeled robot videos. We start by compressing both human and robot videos into unified video tokens. In the pre-training stage, we employ a discrete diffusion model with a mask-and-replace diffusion strategy to predict future video tokens in the latent space. In the fine-tuning stage, we harness the imagined future videos to guide low-level action learning with a limited set of robot data. Experiments demonstrate that our method generates high-fidelity future videos for planning and enhances the fine-tuned policies compared to previous state-of-the-art approaches with superior performance.

## Metadata
- venue: NeurIPS
- year: 2024
- authors: Haoran He, Chenjia Bai, Ling Pan, Weinan Zhang, Bin Zhao, Xuelong Li
- arxiv_id: 
- openreview_id: Q7s8mFWqsx
- anthology_id: 
- pdf_url: https://openreview.net/pdf/27d1f274745ac6699344ffdee0a03b2011997c97.pdf
- published: 2024
- keywords: Imitation Learning, Actionless Video Pre-Training, Video-Based Policy Learning, Discrete Diffusion
