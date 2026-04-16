---
title: "Efficient Perplexity Bound and Ratio Matching in Discrete Diffusion Language Models"
authors: ["Etrit Haxholli", "Yeti Z. Gurbuz", "Oğul Can", "Eli Waxman"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "Mri9WIfxSm"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/1088a82b3e88b074b5b8a81a3a92ea54efaf50c3.pdf"
published: "2025"
categories: []
keywords: ["Discrete Diffusion", "CTMCs", "Ratio Matching", "Score Entropy", "Cross Entropy", "Language Models", "Discrete Flow Matching"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:09+09:00"
---

# Efficient Perplexity Bound and Ratio Matching in Discrete Diffusion Language Models

## Abstract
While continuous diffusion models excel in modeling continuous distributions, their application to categorical data has been less effective. Recent work has shown that ratio-matching through *score-entropy* within a continuous-time discrete Markov chain (CTMC) framework serves as a competitive alternative to autoregressive models in language modeling.
To enhance this framework, we first introduce three new theorems concerning the KL divergence between the data and learned distribution. Our results serve as the discrete counterpart to those established for continuous diffusion models and allow us to derive an improved upper bound of the perplexity. Second, we empirically show that ratio-matching performed by minimizing the *denoising cross-entropy* between the clean and corrupted data enables models to outperform those utilizing score-entropy with up to 10\% lower perplexity/generative-perplexity, and 15\% faster training steps.
 To further support our findings, we introduce and evaluate a novel CTMC transition-rate matrix that allows prediction refinement, and derive the analytic expression for its matrix exponential which facilitates the computation of conditional ratios thus enabling efficient training and generation.

## Metadata
- venue: ICLR
- year: 2025
- authors: Etrit Haxholli, Yeti Z. Gurbuz, Oğul Can, Eli Waxman
- arxiv_id: 
- openreview_id: Mri9WIfxSm
- anthology_id: 
- pdf_url: https://openreview.net/pdf/1088a82b3e88b074b5b8a81a3a92ea54efaf50c3.pdf
- published: 2025
- keywords: Discrete Diffusion, CTMCs, Ratio Matching, Score Entropy, Cross Entropy, Language Models, Discrete Flow Matching
