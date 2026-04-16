---
title: "Efficient semantic uncertainty quantification in language models via diversity-steered sampling"
authors: ["Ji Won Park", "Kyunghyun Cho"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "IiEtQPGVyV"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/a98c7ff39658fbd7515c9e50003f9b26620ff762.pdf"
published: "2025"
categories: []
keywords: ["uncertainty quantification", "large language models", "natural language generation", "semantic diversity", "importance sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:18+09:00"
---

# Efficient semantic uncertainty quantification in language models via diversity-steered sampling

## Abstract
Accurately estimating *semantic* aleatoric and epistemic uncertainties in large language models (LLMs) is particularly challenging in free-form question answering (QA), where obtaining stable estimates often requires many expensive generations. We introduce a **diversity-steered sampler** that discourages semantically redundant outputs during decoding, covers both autoregressive and masked diffusion paradigms, and yields substantial sample-efficiency gains. The key idea is to inject a continuous semantic-similarity penalty into the model’s proposal distribution using a natural language inference (NLI) model lightly finetuned on partial prefixes or intermediate diffusion states. We debias downstream uncertainty estimates with importance reweighting and shrink their variance with control variates. Across four QA benchmarks, our method matches or surpasses baselines while covering more semantic clusters with the same number of samples. Being modular and requiring no gradient access to the base LLM, the framework promises to serve as a drop-in enhancement for uncertainty estimation in risk-sensitive model deployments.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Ji Won Park, Kyunghyun Cho
- arxiv_id: 
- openreview_id: IiEtQPGVyV
- anthology_id: 
- pdf_url: https://openreview.net/pdf/a98c7ff39658fbd7515c9e50003f9b26620ff762.pdf
- published: 2025
- keywords: uncertainty quantification, large language models, natural language generation, semantic diversity, importance sampling
