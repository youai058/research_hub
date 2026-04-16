---
title: "Latent Thought Models with Variational Bayes Inference-Time Computation"
authors: ["Deqian Kong", "Minglu Zhao", "Dehong Xu", "Bo Pang", "Shu Wang", "Edouardo Honig", "Zhangzhang Si", "Chuan Li", "Jianwen Xie", "Sirui Xie", "Ying Nian Wu"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "xCWAcX4pNa"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f5750959d0893dd4857b8dde6621683833a3e3d2.pdf"
published: "2025"
categories: []
keywords: ["Latent thought models", "Inference-time computation", "Language models", "Variational Bayes", "Latent variable model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:25+09:00"
---

# Latent Thought Models with Variational Bayes Inference-Time Computation

## Abstract
We propose a novel class of language models, Latent Thought Models (LTMs), which incorporate explicit latent thought vectors that follow an explicit prior model in latent space. These latent thought vectors guide the autoregressive generation of ground tokens through a Transformer decoder. Training employs a dual-rate optimization process within the classical variational Bayes framework: fast learning of local variational parameters for the posterior distribution of latent vectors (inference-time computation), and slow learning of global decoder parameters. Empirical studies reveal that LTMs possess additional scaling dimensions beyond traditional Large Language Models (LLMs), such as the number of iterations in inference-time computation and number of latent thought vectors. Higher sample efficiency can be achieved by increasing training compute per token, with further gains possible by trading model size for more inference steps. Designed based on these scaling properties, LTMs demonstrate superior sample and parameter efficiency compared to autoregressive models and discrete diffusion models. They significantly outperform these counterparts in validation perplexity and zero-shot language modeling tasks. Additionally, LTMs exhibit emergent few-shot in-context reasoning capabilities that scale with model size, and achieve competitive performance in conditional and unconditional text generation. The project page is available at [https://deqiankong.github.io/blogs/ltm](https://deqiankong.github.io/blogs/ltm).

## Metadata
- venue: ICML
- year: 2025
- authors: Deqian Kong, Minglu Zhao, Dehong Xu, Bo Pang, Shu Wang, Edouardo Honig, Zhangzhang Si, Chuan Li, Jianwen Xie, Sirui Xie, Ying Nian Wu
- arxiv_id: 
- openreview_id: xCWAcX4pNa
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f5750959d0893dd4857b8dde6621683833a3e3d2.pdf
- published: 2025
- keywords: Latent thought models, Inference-time computation, Language models, Variational Bayes, Latent variable model
