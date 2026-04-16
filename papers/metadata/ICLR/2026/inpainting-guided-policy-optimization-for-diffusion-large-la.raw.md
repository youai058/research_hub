---
title: "Inpainting-Guided Policy Optimization for Diffusion Large Language Models"
authors: ["Siyan Zhao", "Mengchen Liu", "Jing Huang", "Miao Liu", "Chenyu Wang", "Bo Liu", "Yuandong Tian", "Guan Pang", "Sean Bell", "Aditya Grover", "Feiyu Chen"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "haVf5e4Q6C"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/763a767f061840d7e61dfc672125a62fc43ba82d.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Large Language Models", "Reinforcement Learning", "Inpainting", "Group Relative Policy Optimization"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:45+09:00"
---

# Inpainting-Guided Policy Optimization for Diffusion Large Language Models

## Abstract
Masked diffusion large language models (dLLMs) are emerging as promising alternatives to autoregressive LLMs, offering competitive performance while supporting unique generation capabilities such as inpainting. We explore how inpainting can inform RL algorithm design for dLLMs. Aligning LLMs with reinforcement learning faces an exploration challenge: sparse reward signals and sample waste when models fail to discover correct solutions. While this inefficiency affects LLMs broadly, dLLMs offer a distinctive opportunity—their inpainting ability can guide exploration. We introduce IGPO (Inpainting Guided Policy Optimization), an RL framework that strategically inserts partial ground-truth reasoning traces during online sampling. Unlike providing full solutions, inpainting steers exploration toward promising trajectory spaces while preserving self-generated reasoning, bridging supervised fine-tuning and reinforcement learning.
We apply IGPO to group-based optimization methods such as GRPO, where exploration failures cause zero advantages and gradients. IGPO restores meaningful gradients while improving sample efficiency. We also propose supervised fine-tuning on synthetically rewritten concise traces that better align with dLLM generation patterns. With additional techniques including entropy-based filtering, our training recipe yields substantial gains across four mathematical benchmarks—GSM8K, Math500, AMC and Minerva—achieving new state-of-the-art results for full-attention masked dLLMs.

## Metadata
- venue: ICLR
- year: 2026
- authors: Siyan Zhao, Mengchen Liu, Jing Huang, Miao Liu, Chenyu Wang, Bo Liu, Yuandong Tian, Guan Pang, Sean Bell, Aditya Grover, Feiyu Chen
- arxiv_id: 
- openreview_id: haVf5e4Q6C
- anthology_id: 
- pdf_url: https://openreview.net/pdf/763a767f061840d7e61dfc672125a62fc43ba82d.pdf
- published: 2026
- keywords: Diffusion Large Language Models, Reinforcement Learning, Inpainting, Group Relative Policy Optimization
