---
title: "GenMol: A Drug Discovery Generalist with Discrete Diffusion"
authors: ["Seul Lee", "Karsten Kreis", "Srimukh Prasad Veccham", "Meng Liu", "Danny Reidenbach", "Yuxing Peng", "Saee Gopal Paliwal", "Weili Nie", "Arash Vahdat"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "KM7pXWG1xj"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7cd104f03cb1d2d901fcfa8be019002ac380d65f.pdf"
published: "2025"
categories: []
keywords: ["drug discovery", "molecule generation", "discrete diffusion"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:24+09:00"
---

# GenMol: A Drug Discovery Generalist with Discrete Diffusion

## Abstract
Drug discovery is a complex process that involves multiple stages and tasks. However, existing molecular generative models can only tackle some of these tasks. We present *Generalist Molecular generative model* (GenMol), a versatile framework that uses only a *single* discrete diffusion model to handle diverse drug discovery scenarios. GenMol generates Sequential Attachment-based Fragment Embedding (SAFE) sequences through non-autoregressive bidirectional parallel decoding, thereby allowing the utilization of a molecular context that does not rely on the specific token ordering while having better sampling efficiency. GenMol uses fragments as basic building blocks for molecules and introduces *fragment remasking*, a strategy that optimizes molecules by regenerating masked fragments, enabling effective exploration of chemical space. We further propose *molecular context guidance* (MCG), a guidance method tailored for masked discrete diffusion of GenMol. GenMol significantly outperforms the previous GPT-based model in *de novo* generation and fragment-constrained generation, and achieves state-of-the-art performance in goal-directed hit generation and lead optimization. These results demonstrate that GenMol can tackle a wide range of drug discovery tasks, providing a unified and versatile approach for molecular design.

## Metadata
- venue: ICML
- year: 2025
- authors: Seul Lee, Karsten Kreis, Srimukh Prasad Veccham, Meng Liu, Danny Reidenbach, Yuxing Peng, Saee Gopal Paliwal, Weili Nie, Arash Vahdat
- arxiv_id: 
- openreview_id: KM7pXWG1xj
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7cd104f03cb1d2d901fcfa8be019002ac380d65f.pdf
- published: 2025
- keywords: drug discovery, molecule generation, discrete diffusion
