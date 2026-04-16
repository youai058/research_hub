---
title: "Consolidating Reinforcement Learning for Multimodal Discrete Diffusion Models"
authors: ["Tianren Ma", "Mu Zhang", "Yibing Wang", "Qixiang Ye"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "9nxCJP4q0i"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e95f466308fe3059a18b8b9762b7883577bf6d80.pdf"
published: "2026"
categories: []
keywords: ["discrete diffusion", "masked diffusion", "math reasoning", "image generation", "reinforcement learning", "GRPO"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:59+09:00"
---

# Consolidating Reinforcement Learning for Multimodal Discrete Diffusion Models

## Abstract
Optimizing discrete diffusion model (DDM) with rewards remains a challenge—the non-autoregressive paradigm makes importance sampling intractable and rollout complex, puzzling reinforcement learning methods such as Group Relative Policy
Optimization (GRPO). In this study, we introduce **MaskGRPO**, the first viable approach to enable scalable multimodal reinforcement learning in discrete diffusion with effective importance sampling and modality-specific adaptations. To this end,
we first clarify the theoretical foundation for DDMs, which facilitates building an importance estimator that captures valuable token fluctuation for gradient updates. We then delicately tailored the rollout method for visual sequences, which yields diverse completions and reliable optimization gradients. Across math reasoning, coding, and visual generation benchmarks, MaskGRPO brings more stable and efficient updates, **doubling** reinforcement learning gains while speeding up training by up to **30%**. This study establishes MaskGRPO as a systematic policy optimization approach and the first practical way for discretized visual diffusion. The code is available at https://github.com/martian422/MaskGRPO.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tianren Ma, Mu Zhang, Yibing Wang, Qixiang Ye
- arxiv_id: 
- openreview_id: 9nxCJP4q0i
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e95f466308fe3059a18b8b9762b7883577bf6d80.pdf
- published: 2026
- keywords: discrete diffusion, masked diffusion, math reasoning, image generation, reinforcement learning, GRPO
