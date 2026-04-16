---
title: "Don't Settle Too Early: Self-Reflective Remasking for Diffusion Language Models"
authors: ["Zemin Huang", "Yuhang Wang", "Zhiyang Chen", "Guo-Jun Qi"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "BsZeTuB5fD"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/90246e1886c5411f65ca9504068c886cbb586062.pdf"
published: "2026"
categories: []
keywords: ["diffusion language model", "discrete diffusion", "masked diffusion model", "language model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:53+09:00"
---

# Don't Settle Too Early: Self-Reflective Remasking for Diffusion Language Models

## Abstract
Mask-based Diffusion Language Models (DLMs) struggle to revise incorrect tokens: once a token is generated, it typically remains fixed. The key challenge is to identify potential errors in the inputs. In this paper, we propose Remasking-enabled Diffusion Language Model (RemeDi), a mask-based DLM that introduces remasking as another fundamental mechanism, enabling more flexible text refinement in diffusion-based text generation. To achieve this, RemeDi jointly predicts token distributions and per-token confidence scores at each step. The confidence scores determine which tokens to be unmasked after the current step, allowing the model to identify tokens with low quality and remask them. These remasked tokens can be resampled with richer context in subsequent steps. We design a remask-aware pipeline to train this ability, including supervised fine-tuning which teaches the model to detect and remask incorrect tokens in addition to predict mask tokens, and reinforcement learning which optimizes full generation trajectories toward higher rewards. Experiments show that RemeDi achieves the state-of-the-art results among open-source DLMs on multiple datasets.

## Metadata
- venue: ICLR
- year: 2026
- authors: Zemin Huang, Yuhang Wang, Zhiyang Chen, Guo-Jun Qi
- arxiv_id: 
- openreview_id: BsZeTuB5fD
- anthology_id: 
- pdf_url: https://openreview.net/pdf/90246e1886c5411f65ca9504068c886cbb586062.pdf
- published: 2026
- keywords: diffusion language model, discrete diffusion, masked diffusion model, language model
