---
title: "Equivariant Denoisers Cannot Copy Graphs: Align Your Graph Diffusion Models"
authors: ["Najwa Laabid", "Severi Rissanen", "Markus Heinonen", "Arno Solin", "Vikas Garg"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "onIro14tHv"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/0677d18340d24d245476ae1a6de2fc8859ba8d68.pdf"
published: "2025"
categories: []
keywords: ["Graph Diffusion", "Discrete Diffusion", "Equivariance", "Symmetries"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:05+09:00"
---

# Equivariant Denoisers Cannot Copy Graphs: Align Your Graph Diffusion Models

## Abstract
Graph diffusion models, dominant in graph generative modeling, remain underexplored for graph-to-graph translation tasks like chemical reaction prediction. We demonstrate that standard permutation equivariant denoisers face fundamental limitations in these tasks due to their inability to break symmetries in noisy inputs. To address this, we propose \emph{aligning} input and target graphs to break input symmetries while preserving permutation equivariance in non-matching graph portions. Using retrosynthesis (i.e., the task of predicting precursors for synthesis of a given target molecule) as our application domain, we show how alignment dramatically improves discrete diffusion model performance from $5$\% to a SOTA-matching $54.7$\% top-1 accuracy. Code is available at https://github.com/Aalto-QuML/DiffAlign.

## Metadata
- venue: ICLR
- year: 2025
- authors: Najwa Laabid, Severi Rissanen, Markus Heinonen, Arno Solin, Vikas Garg
- arxiv_id: 
- openreview_id: onIro14tHv
- anthology_id: 
- pdf_url: https://openreview.net/pdf/0677d18340d24d245476ae1a6de2fc8859ba8d68.pdf
- published: 2025
- keywords: Graph Diffusion, Discrete Diffusion, Equivariance, Symmetries
