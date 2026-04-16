---
title: "DiffuGuard: How Intrinsic Safety is Lost and Found in Diffusion Large Language Models"
authors: ["Zherui Li", "Zheng Nie", "Zhenhong Zhou", "Yue Liu", "Yitong Zhang", "Yu Cheng", "Qingsong Wen", "Kun Wang", "Yufei Guo", "Jiaheng Zhang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "zBPzxhso8M"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/dff7d4f76b3fa2a729a22dbcfb2ae89a7a3ffdd9.pdf"
published: "2026"
categories: []
keywords: ["Large Language Models", "Safety", "Jailbreak Attack"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:57+09:00"
---

# DiffuGuard: How Intrinsic Safety is Lost and Found in Diffusion Large Language Models

## Abstract
The rapid advancement of Diffusion Large Language Models (dLLMs) introduces unprecedented vulnerabilities that are fundamentally distinct from Autoregressive LLMs, stemming from their iterative and parallel generation mechanisms. In this paper, we conduct an in-depth analysis of dLLM vulnerabilities to jailbreak attacks across two distinct dimensions: *intra-step* and *inter-step* dynamics. Experimental results reveal a harmful bias inherent in the standard greedy remasking strategy and identify a critical phenomenon we term Denoising-path Dependence, where the safety of early-stage tokens decisively influences the final output. These findings also indicate that while current decoding strategies constitute a significant vulnerability, dLLMs possess a substantial intrinsic safety potential. To unlock this potential, we propose **DiffuGuard**, a training-free defense framework that addresses vulnerabilities through a dual-stage approach: **Stochastic Annealing Remasking** dynamically introduces controlled randomness to mitigate greedy selection bias, while **Block-level Audit and Repair** exploits internal model representations for autonomous risk detection and guided correction. Comprehensive experiments on four dLLMs demonstrate DiffuGuard's exceptional effectiveness, reducing Attack Success Rate against six diverse jailbreak methods from **47.9%** to **14.7%** while preserving model utility and efficiency.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zherui Li, Zheng Nie, Zhenhong Zhou, Yue Liu, Yitong Zhang, Yu Cheng, Qingsong Wen, Kun Wang, Yufei Guo, Jiaheng Zhang
- arxiv_id: 
- openreview_id: zBPzxhso8M
- anthology_id: 
- pdf_url: https://openreview.net/pdf/dff7d4f76b3fa2a729a22dbcfb2ae89a7a3ffdd9.pdf
- published: 2026
- keywords: Large Language Models, Safety, Jailbreak Attack
