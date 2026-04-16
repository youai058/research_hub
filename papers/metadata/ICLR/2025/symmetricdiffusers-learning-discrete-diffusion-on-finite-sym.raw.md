---
title: "SymmetricDiffusers: Learning Discrete Diffusion on Finite Symmetric Groups"
authors: ["Yongxing Zhang", "Donglin Yang", "Renjie Liao"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "EO8xpnW7aX"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/62dd307a745e636daae0693aef02e033303bd251.pdf"
published: "2025"
categories: []
keywords: ["Finite Symmetric Groups", "Discrete Diffusion", "Permutations", "Riffle Shuffles", "Plackett-Luce Distribution", "Sorting", "Jigsaw Puzzle"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:04+09:00"
---

# SymmetricDiffusers: Learning Discrete Diffusion on Finite Symmetric Groups

## Abstract
The group of permutations $S_n$, also known as the finite symmetric groups, are essential in fields such as combinatorics, physics, and chemistry. However, learning a probability distribution over $S_n$ poses significant challenges due to its intractable size and discrete nature. In this paper, we introduce *SymmetricDiffusers*, a novel discrete diffusion model that simplifies the task of learning a complicated distribution over $S_n$ by decomposing it into learning simpler transitions of the reverse diffusion using deep neural networks. We identify the riffle shuffle as an effective forward transition and provide empirical guidelines for selecting the diffusion length based on the theory of random walks on finite groups. Additionally, we propose a generalized Plackett-Luce (PL) distribution for the reverse transition, which is provably more expressive than the PL distribution. We further introduce a theoretically grounded "denoising schedule" to improve sampling and learning efficiency. Extensive experiments show that our model achieves state-of-the-art or comparable performance on solving tasks including sorting 4-digit MNIST images, jigsaw puzzles, and traveling salesman problems. Our code is released at <https://github.com/DSL-Lab/SymmetricDiffusers>.

## Metadata
- venue: ICLR
- year: 2025
- authors: Yongxing Zhang, Donglin Yang, Renjie Liao
- arxiv_id: 
- openreview_id: EO8xpnW7aX
- anthology_id: 
- pdf_url: https://openreview.net/pdf/62dd307a745e636daae0693aef02e033303bd251.pdf
- published: 2025
- keywords: Finite Symmetric Groups, Discrete Diffusion, Permutations, Riffle Shuffles, Plackett-Luce Distribution, Sorting, Jigsaw Puzzle
