---
title: "Planner Aware Path Learning in Diffusion Language Models Training"
authors: ["Fred Zhangzhi Peng", "Zachary Bezemek", "Jarrid Rector-Brooks", "Shuibai Zhang", "Michael M. Bronstein", "Anru Zhang", "Joey Bose", "Alexander Tong"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "lAlI5FuIf7"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e2c06fe058e41a1c66653e7d6d242b585d84a215.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Language Models", "Discrete Diffusion", "Diffusion Models", "code generation", "protein generation", "text generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:42+09:00"
---

# Planner Aware Path Learning in Diffusion Language Models Training

## Abstract
Diffusion language models have emerged as a powerful alternative to autoregressive models, enabling fast inference through more flexible and parallel generation paths. This flexibility of sampling is unlocked by new engineered sampling strategies, or *planners*, that select more favorable generation paths by iteratively planning---versus uniformly at random---where to denoise along the sequence. However, by modifying the reverse paths via planning, planners create an irrevocable mismatch between the uniformly random denoising paths during training and planning-based inference. In this paper, we systematically investigate the mismatch of discrete diffusion training and inference under planning and theoretically prove that the standard discrete diffusion training evidence lower bound (ELBO) does not accurately describe a denoiser that uses a non-uniform planner. To address this gap, we derive a new planned evidence lower bound (P-ELBO) that incorporates planner-based reverse dynamics directly into the training objective.
Using the P-ELBO, we introduce *Planner Aware Path Learning* (PAPL), a novel training scheme that aligns training and inference under a planned denoiser.
PAPL is implemented as a simple yet effective modification to the standard masked discrete diffusion loss, making it widely applicable and easy to adopt.
Empirically, we show PAPL delivers consistent gains across domains, including a 40\% relative improvement in protein sequences, improved text generation with up to a $4\times$ relative MAUVE gain, and 23\% relative improvement in code generation HumanEval pass@10.

## Metadata
- venue: ICLR
- year: 2026
- authors: Fred Zhangzhi Peng, Zachary Bezemek, Jarrid Rector-Brooks, Shuibai Zhang, Michael M. Bronstein, Anru Zhang, Joey Bose, Alexander Tong
- arxiv_id: 
- openreview_id: lAlI5FuIf7
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e2c06fe058e41a1c66653e7d6d242b585d84a215.pdf
- published: 2026
- keywords: Diffusion Language Models, Discrete Diffusion, Diffusion Models, code generation, protein generation, text generation
