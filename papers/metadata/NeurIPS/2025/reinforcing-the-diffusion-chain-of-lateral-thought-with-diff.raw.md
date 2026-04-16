---
title: "Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models"
authors: ["Zemin Huang", "Zhiyang Chen", "Zijun Wang", "Tiancheng Li", "Guo-Jun Qi"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "aDTcN3yZGE"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/1f5c3bea979f0704bf41ac9ccc06db12a82e2e28.pdf"
published: "2025"
categories: []
keywords: ["reinforcement learning", "diffusion language models", "diffusion chain of lateral thought"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:19+09:00"
---

# Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models

## Abstract
We introduce the Diffusion Chain of Lateral Thought (DCoLT), a reasoning framework for diffusion language models. DCoLT treats each intermediate step in the reverse diffusion process as a latent "thinking" action and optimizes the entire reasoning trajectory to maximize the reward on the correctness of the final answer with outcome-based Reinforcement Learning (RL). Unlike traditional Chain-of-Thought (CoT) methods that follow a causal, linear thinking process, DCoLT allows bidirectional, non-linear reasoning with no strict rule on grammatical correctness amid its intermediate steps of thought. We implement DCoLT on two representative Diffusion Language Models (DLMs). First, we choose SEDD as a representative continuous-time discrete diffusion model, where its concrete score derives a probabilistic policy to maximize the RL reward over the entire sequence of intermediate diffusion steps.  We further consider the discrete-time masked diffusion language model -- LLaDA, and find that the order to predict and unmask tokens plays an essential role to optimize its RL action resulting from the ranking-based Unmasking Policy Module (UPM) defined by the Plackett-Luce model. Experiments on both math and code generation tasks show that using only public data and 16 H800 GPUs, DCoLT-reinforced DLMs outperform other DLMs trained by SFT or RL or even both. Notably, DCoLT-reinforced LLaDA boosts its reasoning accuracy by +9.8%, +5.7%, +11.4%, +19.5% on GSM8K, MATH, MBPP, and HumanEval.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Zemin Huang, Zhiyang Chen, Zijun Wang, Tiancheng Li, Guo-Jun Qi
- arxiv_id: 
- openreview_id: aDTcN3yZGE
- anthology_id: 
- pdf_url: https://openreview.net/pdf/1f5c3bea979f0704bf41ac9ccc06db12a82e2e28.pdf
- published: 2025
- keywords: reinforcement learning, diffusion language models, diffusion chain of lateral thought
