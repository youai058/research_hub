---
title: "Large Language Diffusion Models"
authors: ["Shen Nie", "Fengqi Zhu", "Zebin You", "Xiaolu Zhang", "Jingyang Ou", "Jun Hu", "JUN ZHOU", "Yankai Lin", "Ji-Rong Wen", "Chongxuan Li"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "KnqiC0znVF"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7b4f4c91006394a5b226b046c9b09051cb241d59.pdf"
published: "2025"
categories: []
keywords: ["diffusion language models", "large language models", "masked diffusion models", "discrete diffusion models", "diffusion models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:11+09:00"
---

# Large Language Diffusion Models

## Abstract
The capabilities of large language models (LLMs) are widely regarded as relying on autoregressive models (ARMs). We challenge this notion by introducing *LLaDA*, a diffusion model trained from scratch under the pre-training and supervised fine-tuning (SFT) paradigm. LLaDA employs a forward data masking process and a reverse generation process, parameterized by a Transformer to predict masked tokens. It provides a principled generative approach for probabilistic inference by optimizing a likelihood lower bound. Across extensive benchmarks on general tasks, math, code, and so on, LLaDA demonstrates strong *scalability* and performs comparably to our self-constructed ARM baselines. Remarkably, LLaDA 8B is competitive with strong LLMs like LLaMA3 8B in *in-context learning* and, after SFT, exhibits impressive *instruction-following* abilities in case studies such as multi-turn dialogue. Moreover, LLaDA addresses the reversal curse, surpassing GPT-4o in a reversal poem completion task. Our findings show the promise of diffusion models for language modeling at scale and challenge the common assumption that core LLM capabilities discussed above inherently depend on ARMs. Project page and codes: \url{https://ml-gsai.github.io/LLaDA-demo/}.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Shen Nie, Fengqi Zhu, Zebin You, Xiaolu Zhang, Jingyang Ou, Jun Hu, JUN ZHOU, Yankai Lin, Ji-Rong Wen, Chongxuan Li
- arxiv_id: 
- openreview_id: KnqiC0znVF
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7b4f4c91006394a5b226b046c9b09051cb241d59.pdf
- published: 2025
- keywords: diffusion language models, large language models, masked diffusion models, discrete diffusion models, diffusion models
