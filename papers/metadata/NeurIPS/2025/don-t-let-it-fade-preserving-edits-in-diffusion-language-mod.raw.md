---
title: "Don’t Let It Fade: Preserving Edits in Diffusion Language Models via Token Timestep Allocation"
authors: ["Woojin Kim", "Jaeyoung Do"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "LOVuux2kvs"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/0487fbbdbe79eef1f969f6108add14dd03558215.pdf"
published: "2025"
categories: []
keywords: ["Diffusion Language Models", "Controllable Text Generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:16+09:00"
---

# Don’t Let It Fade: Preserving Edits in Diffusion Language Models via Token Timestep Allocation

## Abstract
Classifier guidance is a widely adopted technique in diffusion language models, used to steer generation toward desired attributes. However, such guidance often introduces instability during the generation process, where token-level updates fluctuate across timesteps. We identify and formally characterize this phenomenon as update-forgetting. This instability disrupts the refinement process by overwriting semantic edits, ultimately degrading fluency and coherence, which is particularly problematic in tasks like controllable text generation. To address this, we propose TTA-Diffusion, a novel inference-time approach that dynamically allocates timesteps per token based on refinement needs. Unlike conventional diffusion models that apply uniform updates, TTA-Diffusion employs structured timestep allocation, preserving stable tokens while allowing uncertain tokens to undergo progressive adjustment. Experimental results across diverse tasks demonstrate that TTA-Diffusion significantly outperforms both diffusion-based and auto-regressive baselines in fluency and control accuracy while improving computational efficiency by reducing the number of required timesteps. On the sentiment control task, TTA-Diffusion achieves over 20\% higher accuracy and nearly half the perplexity of prior diffusion models, using less than one-fifth the denoising steps. This work highlights the importance of mitigating fluctuations in token updates and promoting a balanced refinement process, thereby enhancing stability and controllability in controllable language modeling.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Woojin Kim, Jaeyoung Do
- arxiv_id: 
- openreview_id: LOVuux2kvs
- anthology_id: 
- pdf_url: https://openreview.net/pdf/0487fbbdbe79eef1f969f6108add14dd03558215.pdf
- published: 2025
- keywords: Diffusion Language Models, Controllable Text Generation
