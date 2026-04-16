---
title: "Tractable Transformers for Flexible Conditional Generation"
authors: ["Anji Liu", "Xuejie Liu", "Dayuan Zhao", "Mathias Niepert", "Yitao Liang", "Guy Van den Broeck"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "iCTybKNnqb"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/e90376ffd9c98c1a87d3fa91706ce4a993ae6b91.pdf"
published: "2025"
categories: []
keywords: ["Generative Models", "Conditional Generation"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:23+09:00"
---

# Tractable Transformers for Flexible Conditional Generation

## Abstract
Non-autoregressive (NAR) generative models are valuable because they can handle diverse conditional generation tasks in a more principled way than their autoregressive (AR) counterparts, which are constrained by sequential dependency requirements. Recent advancements in NAR models, such as diffusion language models, have demonstrated superior performance in unconditional generation compared to AR models (e.g., GPTs) of similar sizes. However, such improvements do not always lead to improved conditional generation performance. We show that a key reason for this gap is the difficulty in generalizing to conditional probability queries unseen during training. As a result, strong unconditional generation performance does not guarantee high-quality conditional generation. This paper proposes Tractable Transformers (Tracformer), a Transformer-based generative model that is more robust to different conditional generation tasks. Unlike existing models that rely solely on global contextual features derived from full inputs, Tracformers incorporate a sparse Transformer encoder to capture both local and global contextual information. This information is routed through a decoder for conditional generation. Empirical results demonstrate that Tracformers achieve state-of-the-art conditional generation performance on text modeling compared to recent diffusion and AR model baselines.

## Metadata
- venue: ICML
- year: 2025
- authors: Anji Liu, Xuejie Liu, Dayuan Zhao, Mathias Niepert, Yitao Liang, Guy Van den Broeck
- arxiv_id: 
- openreview_id: iCTybKNnqb
- anthology_id: 
- pdf_url: https://openreview.net/pdf/e90376ffd9c98c1a87d3fa91706ce4a993ae6b91.pdf
- published: 2025
- keywords: Generative Models, Conditional Generation
