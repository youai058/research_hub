---
title: "Structure Language Models for Protein Conformation Generation"
authors: ["Jiarui Lu", "Xiaoyin Chen", "Stephen Zhewen Lu", "Chence Shi", "Hongyu Guo", "Yoshua Bengio", "Jian Tang"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "OzUNDnpQyd"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/063242f3610e3ab2e08fd2073e307b10d917dffb.pdf"
published: "2025"
categories: []
keywords: ["protein", "conformation generation", "conformation sampling", "generative models", "language models", "diffusion models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:07+09:00"
---

# Structure Language Models for Protein Conformation Generation

## Abstract
Proteins adopt multiple structural conformations to perform their diverse biological functions, and understanding these conformations is crucial for advancing drug discovery. Traditional physics-based simulation methods often struggle with sampling equilibrium conformations and are computationally expensive. Recently, deep generative models have shown promise in generating protein conformations as a more efficient alternative. However, these methods predominantly rely on the diffusion process within a 3D geometric space, which typically centers around the vicinity of metastable states and is often inefficient in terms of runtime. In this paper, we introduce Structure Language Modeling (SLM) as a novel framework for efficient protein conformation generation. Specifically, the protein structures are first encoded into a compact latent space using a discrete variational auto-encoder, followed by conditional language modeling that effectively captures sequence-specific conformation distributions.  This enables a more efficient and interpretable exploration of diverse ensemble modes compared to existing methods. Based on this general framework, we instantiate SLM with various popular LM architectures as well as proposing the ESMDiff, a novel BERT-like structure language model fine-tuned from ESM3 with masked diffusion. We verify our approach in various scenarios, including the equilibrium dynamics of BPTI, conformational change pairs, and intrinsically disordered proteins. SLM provides a highly efficient solution, offering a 20-100x speedup than existing methods in generating diverse conformations, shedding light on promising avenues for future research.

## Metadata
- venue: ICLR
- year: 2025
- authors: Jiarui Lu, Xiaoyin Chen, Stephen Zhewen Lu, Chence Shi, Hongyu Guo, Yoshua Bengio, Jian Tang
- arxiv_id: 
- openreview_id: OzUNDnpQyd
- anthology_id: 
- pdf_url: https://openreview.net/pdf/063242f3610e3ab2e08fd2073e307b10d917dffb.pdf
- published: 2025
- keywords: protein, conformation generation, conformation sampling, generative models, language models, diffusion models
