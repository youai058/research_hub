---
title: "Non-Markovian Discrete Diffusion with Causal Language Models"
authors: ["Yangtian Zhang", "Sizhuang He", "Daniel Levine", "Lawrence Zhao", "David Zhang", "Syed A Rizvi", "Shiyang Zhang", "Emanuele Zappala", "Rex Ying", "David van Dijk"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "qYSgnmT3dp"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e5aeb1f0ea65eb4eed5112fbeb936bfc00bc30be.pdf"
published: "2025"
categories: []
keywords: ["Generative Model", "Causal Language Model"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:15+09:00"
---

# Non-Markovian Discrete Diffusion with Causal Language Models

## Abstract
Discrete diffusion models offer a flexible, controllable approach to structured sequence generation, yet they still lag behind causal language models in expressive power. A key limitation lies in their reliance on the Markovian assumption, which restricts each step to condition only on the current state, leading to potential uncorrectable error accumulation.
In this paper, We introduce CaDDi, a discrete diffusion model that conditions on the entire generative trajectory, thereby lifting the Markov constraint and allowing the model to revisit and improve past states. By unifying sequential (causal) and temporal (diffusion) reasoning in a single non‑Markovian transformer, CaDDi also treats standard causal language models as a special case and permits the direct reuse of pretrained LLM weights with no architectural changes. Empirically, CaDDi outperforms state‑of‑the‑art discrete diffusion baselines on natural‑language benchmarks, substantially narrowing the remaining gap to large autoregressive transformers.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Yangtian Zhang, Sizhuang He, Daniel Levine, Lawrence Zhao, David Zhang, Syed A Rizvi, Shiyang Zhang, Emanuele Zappala, Rex Ying, David van Dijk
- arxiv_id: 
- openreview_id: qYSgnmT3dp
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e5aeb1f0ea65eb4eed5112fbeb936bfc00bc30be.pdf
- published: 2025
- keywords: Generative Model, Causal Language Model
