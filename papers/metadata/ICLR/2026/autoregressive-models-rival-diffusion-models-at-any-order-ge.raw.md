---
title: "Autoregressive Models Rival Diffusion Models at ANY-ORDER Generation"
authors: ["Tianqi Du", "Lizhe Fang", "Weijie Yang", "Chenheng Zhang", "Zeming Wei", "Yifei Wang", "Yisen Wang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "vtDUomlazQ"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7dcc47a06173fe1a7c807a850221126764c5348a.pdf"
published: "2026"
categories: []
keywords: ["Large language model", "permutation language model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:51+09:00"
---

# Autoregressive Models Rival Diffusion Models at ANY-ORDER Generation

## Abstract
Diffusion language models enable any-order generation and bidirectional conditioning, offering appealing flexibility for tasks such as infilling, rewriting, and self-correction. However, their formulation—predicting one part of a sequence from another within a single-step dependency—limits modeling depth and often yields lower sample quality and stability than autoregressive (AR) models. To address this, we revisit autoregressive modeling as a foundation and reformulate diffusion-style training into a structured multi-group prediction process. We propose Any-order Any-subset Autoregressive modeling (A3), a generalized framework that extends the standard AR factorization to arbitrary token groups and generation orders. A3 preserves the probabilistic rigor and multi-layer dependency modeling of AR while inheriting diffusion models' flexibility for parallel and bidirectional generation. We implement A3 through a two-stream attention architecture and a progressive adaptation strategy that transitions pretrained AR models toward any-order prediction. Experiments on question answering, commonsense reasoning, and story infilling demonstrate that A3 outperforms diffusion-based models while maintaining flexible decoding. This work offers a unified approach for a flexible, efficient, and novel language modeling paradigm. Code is at https://github.com/PKU-ML/Any-order-Any-subset-AR.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tianqi Du, Lizhe Fang, Weijie Yang, Chenheng Zhang, Zeming Wei, Yifei Wang, Yisen Wang
- arxiv_id: 
- openreview_id: vtDUomlazQ
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7dcc47a06173fe1a7c807a850221126764c5348a.pdf
- published: 2026
- keywords: Large language model, permutation language model
