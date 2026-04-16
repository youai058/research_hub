---
title: "Informed Correctors for Discrete Diffusion Models"
authors: ["Yixiu Zhao", "Jiaxin Shi", "Feng Chen", "Shaul Druckmann", "Lester Mackey", "Scott Linderman"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "HDeIb67lJe"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/33f835f8abacae18719b389f0a413d72b937fe5b.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion", "diffusion models", "generative models", "transformers", "predictor corrector sampling", "Gibbs sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:16+09:00"
---

# Informed Correctors for Discrete Diffusion Models

## Abstract
Discrete diffusion has emerged as a powerful framework for generative modeling in discrete domains, yet efficiently sampling from these models remains challenging. Existing sampling strategies often struggle to balance computation and sample quality when the number of sampling steps is reduced, even when the model has learned the data distribution well. To address these limitations, we propose a predictor-corrector sampling scheme where the corrector is informed by the diffusion model to more reliably counter the accumulating approximation errors. To further enhance the effectiveness of our informed corrector, we introduce complementary architectural modifications based on hollow transformers and a simple tailored training objective that leverages more training signal. We use a synthetic example to illustrate the failure modes of existing samplers and show how informed correctors alleviate these problems. On the Text8 dataset, the informed corrector improves sample quality by generating text with significantly fewer errors than the baselines. On tokenized ImageNet 256x256, this approach consistently produces superior samples with fewer steps, achieving improved FID scores for discrete diffusion models. These results underscore the potential of informed correctors for fast and high-fidelity generation using discrete diffusion.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yixiu Zhao, Jiaxin Shi, Feng Chen, Shaul Druckmann, Lester Mackey, Scott Linderman
- arxiv_id: 
- openreview_id: HDeIb67lJe
- anthology_id: 
- pdf_url: https://openreview.net/pdf/33f835f8abacae18719b389f0a413d72b937fe5b.pdf
- published: 2025
- keywords: Discrete diffusion, diffusion models, generative models, transformers, predictor corrector sampling, Gibbs sampling
