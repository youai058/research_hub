---
title: "MDSGen: Fast and Efficient Masked Diffusion Temporal-Aware Transformers for Open-Domain Sound Generation"
authors: ["Trung X. Pham", "Tri Ton", "Chang D. Yoo"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "yFEqYwgttJ"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/ac9a020becd94dd25f980950f2ac0b59550f2139.pdf"
published: "2025"
categories: []
keywords: ["vision-guided audio generation", "fast inference", "open-domain sound synthesis", "masked diffusion models", "temporal learning", "visual sound source localization", "generative AI"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:09+09:00"
---

# MDSGen: Fast and Efficient Masked Diffusion Temporal-Aware Transformers for Open-Domain Sound Generation

## Abstract
We introduce MDSGen, a novel framework for vision-guided open-domain sound generation optimized for model parameter size, memory consumption, and inference speed. This framework incorporates two key innovations: (1) a redundant video feature removal module that filters out unnecessary visual information, and (2) a temporal-aware masking strategy that leverages temporal context for enhanced audio generation accuracy. In contrast to existing resource-heavy Unet-based models, MDSGen employs denoising masked diffusion transformers,  facilitating efficient generation without reliance on pre-trained diffusion models. Evaluated on the benchmark VGGSound dataset, our smallest model (5M parameters) achieves 97.9% alignment accuracy, using 172x fewer parameters, 371% less memory, and offering 36x faster inference than the current 860M-parameter state-of-the-art model (93.9% accuracy). The larger model (131M parameters) reaches nearly 99% accuracy while requiring 6.5x fewer parameters. These results highlight the scalability and effectiveness of our approach. The code is available at https://bit.ly/mdsgen.

## Metadata
- venue: ICLR
- year: 2025
- authors: Trung X. Pham, Tri Ton, Chang D. Yoo
- arxiv_id: 
- openreview_id: yFEqYwgttJ
- anthology_id: 
- pdf_url: https://openreview.net/pdf/ac9a020becd94dd25f980950f2ac0b59550f2139.pdf
- published: 2025
- keywords: vision-guided audio generation, fast inference, open-domain sound synthesis, masked diffusion models, temporal learning, visual sound source localization, generative AI
