---
title: "Membership Inference Attacks Against Fine-tuned Diffusion Language Models"
authors: ["Yuetian Chen", "Kaiyuan Zhang", "Yuntao Du", "Edoardo Stoppa", "Charles Fleming", "Ashish Kundu", "Bruno Ribeiro", "Ninghui Li"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "oWKJursYpW"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/dd4dc437a4c92e5f8428fe5dd1a24566f7b1074f.pdf"
published: "2026"
categories: []
keywords: ["Membership Inference Attack", "LLM", "AI Privacy"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:46+09:00"
---

# Membership Inference Attacks Against Fine-tuned Diffusion Language Models

## Abstract
Diffusion Language Models (DLMs) represent a promising alternative to autoregressive language models, using bidirectional masked token prediction. Yet their susceptibility to privacy leakage via Membership Inference Attacks (MIA) remains critically underexplored. This paper presents the first systematic investigation of MIA vulnerabilities in DLMs. Unlike the autoregressive models' single fixed prediction pattern, DLMs' multiple maskable configurations exponentially increase attack opportunities. This ability to probe many independent masks dramatically improves detection chances. To exploit this, we introduce SAMA (Subset-Aggregated Membership Attack), which addresses the sparse signal challenge through robust aggregation. SAMA samples masked subsets across progressive densities and applies sign-based statistics that remain effective despite heavy-tailed noise. Through inverse-weighted aggregation prioritizing sparse masks' cleaner signals, SAMA transforms sparse memorization detection into a robust voting mechanism. Experiments on nine datasets show SAMA achieves 30\% relative AUC improvement over the best baseline, with up to 8$\times$ improvement at low false positive rates. These findings reveal significant, previously unknown vulnerabilities in DLMs, necessitating the development of tailored privacy defenses.

## Metadata
- venue: ICLR
- year: 2026
- authors: Yuetian Chen, Kaiyuan Zhang, Yuntao Du, Edoardo Stoppa, Charles Fleming, Ashish Kundu, Bruno Ribeiro, Ninghui Li
- arxiv_id: 
- openreview_id: oWKJursYpW
- anthology_id: 
- pdf_url: https://openreview.net/pdf/dd4dc437a4c92e5f8428fe5dd1a24566f7b1074f.pdf
- published: 2026
- keywords: Membership Inference Attack, LLM, AI Privacy
