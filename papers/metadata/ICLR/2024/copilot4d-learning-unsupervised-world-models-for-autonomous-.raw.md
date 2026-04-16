---
title: "Copilot4D: Learning Unsupervised World Models for Autonomous Driving via Discrete Diffusion"
authors: ["Lunjun Zhang", "Yuwen Xiong", "Ze Yang", "Sergio Casas", "Rui Hu", "Raquel Urtasun"]
venue: "ICLR"
year: 2024
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Psl75UCoZM"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/050b9f131ed2c13af3fa8c734f819689ae777809.pdf"
published: "2024"
categories: []
keywords: ["discrete diffusion; world model; autonomous driving"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:30+09:00"
---

# Copilot4D: Learning Unsupervised World Models for Autonomous Driving via Discrete Diffusion

## Abstract
Learning world models can teach an agent how the world works in an unsupervised manner. Even though it can be viewed as a special case of sequence modeling, progress for scaling world models on robotic applications such as autonomous driving has been somewhat less rapid than scaling language models with Generative Pre-trained Transformers (GPT). We identify two reasons as major bottlenecks: dealing with complex and unstructured observation space, and having a scalable generative model. Consequently, we propose Copilot4D, a novel world modeling approach that first tokenizes sensor observations with VQVAE, then predicts the future via discrete diffusion. To efficiently decode and denoise tokens in parallel, we recast Masked Generative Image Transformer as discrete diffusion and enhance it with a few simple changes, resulting in notable improvement. When applied to learning world models on point cloud observations, Copilot4D reduces prior SOTA Chamfer distance by more than 65% for 1s prediction, and more than 50% for 3s prediction, across NuScenes, KITTI Odometry, and Argoverse2 datasets. Our results demonstrate that discrete diffusion on tokenized agent experience can unlock the power of GPT-like unsupervised learning for robotics.

## Metadata
- venue: ICLR
- year: 2024
- authors: Lunjun Zhang, Yuwen Xiong, Ze Yang, Sergio Casas, Rui Hu, Raquel Urtasun
- arxiv_id: 
- openreview_id: Psl75UCoZM
- anthology_id: 
- pdf_url: https://openreview.net/pdf/050b9f131ed2c13af3fa8c734f819689ae777809.pdf
- published: 2024
- keywords: discrete diffusion; world model; autonomous driving
