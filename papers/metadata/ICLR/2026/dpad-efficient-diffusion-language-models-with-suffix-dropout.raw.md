---
title: "DPad: Efficient Diffusion Language Models with Suffix Dropout"
authors: ["Xinhua Chen", "Sitao Huang", "Cong Guo", "Chiyue Wei", "Yintao He", "Jianyi Zhang", "Hai Helen Li", "Yiran Chen"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "0yOsSMU1eY"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/46ecc657020cdb97fefb06349dd91a84d6e72073.pdf"
published: "2026"
categories: []
keywords: ["Diffusion-based Large Language Models", "Model Optimization and Efficiency", "Token Pruning", "Model Explainability"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:45+09:00"
---

# DPad: Efficient Diffusion Language Models with Suffix Dropout

## Abstract
Diffusion-based Large Language Models (dLLMs) parallelize text generation by framing decoding as a denoising process, but suffer from high computational overhead since they predict all future suffix tokens at each step while retaining only a small fraction.  We propose $\textbf{Diffusion Scratchpad} (\textbf{\textit{DPad}})$, a training-free method that restricts attention to a structured subset of suffix tokens, preserving fidelity while eliminating redundancy.  $\textit{DPad}$ integrates two strategies: (i) a $\textit{sliding window}$, which maintains a fixed-length suffix window, and (ii) $\textit{distance-decay dropout}$, which deterministically removes distant suffix tokens before attention computation.  This concise design is compatible with existing optimizations such as parallel decoding and prefix caching, and lends itself to a lightweight implementation.  Comprehensive evaluations across multiple benchmarks on $\texttt{LLaDA}$ and $\texttt{Dream}$ models demonstrate that $\textit{DPad}$ delivers up to $\mathbf{61.4\times}$ speedup over vanilla dLLMs while maintaining comparable accuracy, highlighting its potential for efficient and scalable long-sequence inference.

## Metadata
- venue: ICLR
- year: 2026
- authors: Xinhua Chen, Sitao Huang, Cong Guo, Chiyue Wei, Yintao He, Jianyi Zhang, Hai Helen Li, Yiran Chen
- arxiv_id: 
- openreview_id: 0yOsSMU1eY
- anthology_id: 
- pdf_url: https://openreview.net/pdf/46ecc657020cdb97fefb06349dd91a84d6e72073.pdf
- published: 2026
- keywords: Diffusion-based Large Language Models, Model Optimization and Efficiency, Token Pruning, Model Explainability
