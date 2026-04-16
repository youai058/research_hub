---
title: "MMaDA: Multimodal Large Diffusion Language Models"
authors: ["Ling Yang", "Ye Tian", "Bowen Li", "Xinchen Zhang", "Ke Shen", "Yunhai Tong", "Mengdi Wang"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "wczmXLuLGd"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7cf07f47b6988f90481532d5181d8605e72a836f.pdf"
published: "2025"
categories: []
keywords: ["Unified Diffusion Foundation Model", "Reinforcement Learning", "LLM Reasoning", "Multimodal Understanding", "Image Generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:20+09:00"
---

# MMaDA: Multimodal Large Diffusion Language Models

## Abstract
We introduce MMaDA, a novel class of multimodal diffusion foundation models designed to achieve superior performance across diverse domains such as textual reasoning, multimodal understanding, and text-to-image generation. The approach is distinguished by three key innovations: (i) MMaDA adopts a unified diffusion architecture with a shared probabilistic formulation and a modality-agnostic design, eliminating the need for modality-specific components. This architecture ensures seamless integration and processing across different data types. (ii) We implement a mixed long chain-of-thought (CoT) fine-tuning strategy that curates a unified CoT format across modalities. By aligning reasoning processes between textual and visual domains, this strategy facilitates cold-start training for the final reinforcement learning (RL) stage, thereby enhancing the model's ability to handle complex tasks from the outset. (iii) We propose UniGRPO, a unified policy-gradient-based RL algorithm specifically tailored for diffusion foundation models. Utilizing diversified reward modeling, UniGRPO unifies post-training across both reasoning and generation tasks, ensuring consistent performance improvements. Experimental results demonstrate that MMaDA-8B exhibits strong generalization capabilities as a unified multimodal foundation model. It surpasses powerful models like LLaMA-3-7B and Qwen2-7B in textual reasoning, outperforms Show-o and SEED-X in multimodal understanding, and excels over SDXL and Janus in text-to-image generation. These achievements highlight MMaDA's effectiveness in bridging the gap between pretraining and post-training within unified diffusion architectures, providing a comprehensive framework for future research and development. We open-source our code and trained models at: https://github.com/Gen-Verse/MMaDA

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Ling Yang, Ye Tian, Bowen Li, Xinchen Zhang, Ke Shen, Yunhai Tong, Mengdi Wang
- arxiv_id: 
- openreview_id: wczmXLuLGd
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7cf07f47b6988f90481532d5181d8605e72a836f.pdf
- published: 2025
- keywords: Unified Diffusion Foundation Model, Reinforcement Learning, LLM Reasoning, Multimodal Understanding, Image Generation
