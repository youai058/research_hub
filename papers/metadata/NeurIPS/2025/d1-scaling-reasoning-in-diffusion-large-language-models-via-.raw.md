---
title: "d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning"
authors: ["Siyan Zhao", "Devaansh Gupta", "Qinqing Zheng", "Aditya Grover"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "spotlight"
arxiv_id: ""
openreview_id: "7ZVRlBFuEv"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/ebf91a9858396ccac623909d304bcae2cbd2c42f.pdf"
published: "2025"
categories: []
keywords: ["diffusion language models", "post-training", "reinforcement learning", "reasoning", "large language models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:12+09:00"
---

# d1: Scaling Reasoning in Diffusion Large Language Models via Reinforcement Learning

## Abstract
Recent large language models (LLMs) have demonstrated strong reasoning capabilities that benefits from online reinforcement learning (RL).
These capabilities have primarily been demonstrated within the left-to-right autoregressive (AR) generation paradigm. 
In contrast, non-autoregressive paradigms based on diffusion generate text in a coarse-to-fine manner. Although recent diffusion-based large language models (dLLMs) have achieved competitive language modeling performance compared to their AR counterparts, it remains unclear if dLLMs can also leverage recent advances in LLM reasoning.
To this end, we propose, a framework to adapt pre-trained masked dLLMs into reasoning models via a combination of supervised finetuning (SFT) and RL.
Specifically, we develop and extend techniques to improve reasoning in pretrained dLLMs: (a) we utilize a masked SFT technique to distill knowledge and instill self-improvement behavior directly from existing datasets, and (b) we introduce a novel critic-free, policy-gradient based RL algorithm called diffu-GRPO, the first integration of policy gradient methods to masked dLLMs. Through empirical studies, we investigate the performance of different post-training recipes on multiple mathematical and planning benchmarks. We find that d1 yields the best performance and significantly improves performance of a state-of-the-art dLLM.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Siyan Zhao, Devaansh Gupta, Qinqing Zheng, Aditya Grover
- arxiv_id: 
- openreview_id: 7ZVRlBFuEv
- anthology_id: 
- pdf_url: https://openreview.net/pdf/ebf91a9858396ccac623909d304bcae2cbd2c42f.pdf
- published: 2025
- keywords: diffusion language models, post-training, reinforcement learning, reasoning, large language models
