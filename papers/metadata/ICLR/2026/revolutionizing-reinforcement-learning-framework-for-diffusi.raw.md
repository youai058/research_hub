---
title: "Revolutionizing Reinforcement Learning Framework for Diffusion Large Language Models"
authors: ["Yinjie Wang", "Ling Yang", "Bowen Li", "Ye Tian", "Ke Shen", "Mengdi Wang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "KNAyc9DMe3"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e7f634ab6a9edbb06d5c0fdde1ff97ca267fae7b.pdf"
published: "2026"
categories: []
keywords: ["Diffusion Language Models", "Reinforcement Learning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:59+09:00"
---

# Revolutionizing Reinforcement Learning Framework for Diffusion Large Language Models

## Abstract
The extension of diffusion models to language tasks has shown promising results, but their post-training methods remain largely unexplored. We highlight the importance of aligning a diffusion language model’s preference-inference trajectory with its post-training objective. To this end, we propose TraceRL, a trajectory-aware reinforcement learning framework for DLMs that incorporates information from inference trajectories into post-training and is applicable to both full-attention and block-attention diffusion models. We also introduce a diffusion-based value model that enhances training stability and naturally accommodates process rewards. We demonstrate TraceRL’s superiority in enhancing a model’s reasoning ability on complex math and coding tasks, as well as its applicability in scaling block diffusion models to larger block sizes. Employing TraceRL, we derive a series of state-of-the-art diffusion language models, namely TraDo. Although smaller than Qwen2.5-7B-Instruct, TraDo-4B-Instruct consistently outperforms it on complex math reasoning tasks. TraDo-8B-Instruct achieves 4.5% higher accuracy on MATH500 than Qwen2.5-7B-Instruct and 6.6% higher accuracy on LiveCodeBench-V2 than Llama3.1-8B-Instruct. Through curriculum learning, we also develop the first 8B-scale long-CoT diffusion language model. We open-source our code at [https://github.com/Gen-Verse/dLLM-RL](https://github.com/Gen-Verse/dLLM-RL).

## Metadata
- venue: ICLR
- year: 2026
- authors: Yinjie Wang, Ling Yang, Bowen Li, Ye Tian, Ke Shen, Mengdi Wang
- arxiv_id: 
- openreview_id: KNAyc9DMe3
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e7f634ab6a9edbb06d5c0fdde1ff97ca267fae7b.pdf
- published: 2026
- keywords: Diffusion Language Models, Reinforcement Learning
