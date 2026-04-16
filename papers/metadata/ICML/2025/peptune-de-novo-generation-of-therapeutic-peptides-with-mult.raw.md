---
title: "PepTune: De Novo Generation of Therapeutic Peptides with Multi-Objective-Guided Discrete Diffusion"
authors: ["Sophia Tang", "Yinuo Zhang", "Pranam Chatterjee"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "FQoy1Y1Hd8"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/dbd596c65b878260caabd55fd37c386fcb0db403.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion", "multi-objective optimization", "therapeutic peptides"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:26+09:00"
---

# PepTune: De Novo Generation of Therapeutic Peptides with Multi-Objective-Guided Discrete Diffusion

## Abstract
We present **PepTune**, a multi-objective discrete diffusion model for simultaneous generation and optimization of therapeutic peptide SMILES. Built on the Masked Discrete Language Model (MDLM) framework, PepTune ensures valid peptide structures with a novel bond-dependent masking schedule and invalid loss function. To guide the diffusion process, we introduce **Monte Carlo Tree Guidance (MCTG)**, an inference-time multi-objective guidance algorithm that balances exploration and exploitation to iteratively refine Pareto-optimal sequences. MCTG integrates classifier-based rewards with search-tree expansion, overcoming gradient estimation challenges and data sparsity. Using PepTune, we generate diverse, chemically-modified peptides simultaneously optimized for multiple therapeutic properties, including target binding affinity, membrane permeability, solubility, hemolysis, and non-fouling for various disease-relevant targets. In total, our results demonstrate that MCTG for masked discrete diffusion is a powerful and modular approach for multi-objective sequence design in discrete state spaces.

## Metadata
- venue: ICML
- year: 2025
- authors: Sophia Tang, Yinuo Zhang, Pranam Chatterjee
- arxiv_id: 
- openreview_id: FQoy1Y1Hd8
- anthology_id: 
- pdf_url: https://openreview.net/pdf/dbd596c65b878260caabd55fd37c386fcb0db403.pdf
- published: 2025
- keywords: Discrete diffusion, multi-objective optimization, therapeutic peptides
