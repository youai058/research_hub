---
title: "Improving Discrete Diffusion Unmasking Policies Beyond Explicit Reference Policies"
authors: ["Chunsan Hong", "Seonho An", "Min-Soo Kim", "Jong Chul Ye"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "on6cb46OhD"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7313059dc9a83c0e83e025791de01b9b263930d1.pdf"
published: "2026"
categories: []
keywords: ["discrete diffusion models", "masked diffusion models", "reinforcement learning"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:56+09:00"
---

# Improving Discrete Diffusion Unmasking Policies Beyond Explicit Reference Policies

## Abstract
Masked diffusion models (MDMs) have recently emerged as a novel framework for language modeling. MDMs generate sentences by iteratively denoising masked sequences, filling in [MASK] tokens step by step. Although MDMs support any-order sampling, performance is highly sensitive to the choice of which position to unmask next. Prior work typically relies on rule-based schedules (e.g., max-confidence, max-margin), which provide ad hoc improvements. In contrast, we replace these heuristics with a learned scheduler. Specifically, we cast denoising as a KL–regularized Markov decision process (MDP) with an explicit reference policy and optimize a regularized objective that admits policy-improvement and convergence guarantees under standard assumptions. We prove that the optimized policy under this framework generates samples that more closely match the data distribution than heuristic schedules. Empirically, across four benchmarks, our learned policy consistently outperforms max-confidence: for example, on SUDOKU, where unmasking order is critical, it yields a 22% gain over random and a 12% gain over max-confidence.

## Metadata
- venue: ICLR
- year: 2026
- authors: Chunsan Hong, Seonho An, Min-Soo Kim, Jong Chul Ye
- arxiv_id: 
- openreview_id: on6cb46OhD
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7313059dc9a83c0e83e025791de01b9b263930d1.pdf
- published: 2026
- keywords: discrete diffusion models, masked diffusion models, reinforcement learning
