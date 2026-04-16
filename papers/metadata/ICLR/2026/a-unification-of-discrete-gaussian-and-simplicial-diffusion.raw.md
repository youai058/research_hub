---
title: "A Unification of Discrete, Gaussian, and Simplicial Diffusion"
authors: ["Nuria Alina Chandra", "Yucen Lily Li", "Alan Nawzad Amin", "Alex Ali", "Joshua Rollins", "Sebastian W. Ober", "Aniruddh Raghu", "Andrew Gordon Wilson"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "1taAXRcm21"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/d43eb9abe9d803bfee5fd845e2bb6dd7e1543dc8.pdf"
published: "2026"
categories: []
keywords: ["discrete diffusion", "simplicial diffusion", "gaussian diffusion", "generative models", "proteins", "dna"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:45+09:00"
---

# A Unification of Discrete, Gaussian, and Simplicial Diffusion

## Abstract
To model discrete sequences such as DNA, proteins, and language using diffusion, practitioners must choose between three major methods: diffusion in discrete space, Gaussian diffusion in Euclidean space, or diffusion on the simplex. Despite their shared goal, these models have disparate algorithms, theoretical structures, and tradeoffs: discrete diffusion has the most natural domain, Gaussian diffusion has more mature algorithms, and diffusion on the simplex in principle combines the strengths of the other two but in practice suffers from a numerically unstable stochastic processes. Ideally we could see each of these models as instances of the same underlying framework, and enable practitioners to switch between models for downstream applications.  However previous theories have only considered connections in special cases. Here we build a theory unifying all three methods of discrete diffusion as different parameterizations of the same underlying process: the Wright-Fisher population genetics model. In particular, we find simplicial and Gaussian diffusion as two large-population limits. Our theory formally connects the likelihoods and hyperparameters of these models and leverages decades of mathematical genetics literature to unlock stable simplicial diffusion. Finally, we relieve the practitioner of balancing model trade-offs by demonstrating it is possible to train a single model that can perform diffusion in any of these three domains at test time. Our experiments show that Wright-Fisher simplicial diffusion is more stable and outperforms previous simplicial diffusion models on conditional DNA generation. We also show that we can train models on multiple domains at once that are competitive with models trained on any individual domain.

## Metadata
- venue: ICLR
- year: 2026
- authors: Nuria Alina Chandra, Yucen Lily Li, Alan Nawzad Amin, Alex Ali, Joshua Rollins, Sebastian W. Ober, Aniruddh Raghu, Andrew Gordon Wilson
- arxiv_id: 
- openreview_id: 1taAXRcm21
- anthology_id: 
- pdf_url: https://openreview.net/pdf/d43eb9abe9d803bfee5fd845e2bb6dd7e1543dc8.pdf
- published: 2026
- keywords: discrete diffusion, simplicial diffusion, gaussian diffusion, generative models, proteins, dna
