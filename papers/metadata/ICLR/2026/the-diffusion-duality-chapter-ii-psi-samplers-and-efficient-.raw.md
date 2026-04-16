---
title: "The Diffusion Duality, Chapter II: $\\Psi$-Samplers and Efficient Curriculum"
authors: ["Justin Deschenaux", "Caglar Gulcehre", "Subham Sekhar Sahoo"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "RSIoYWIzaP"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/65dec78421c865e339a1d21e62d95fb173cc74a8.pdf"
published: "2026"
categories: []
keywords: ["diffusion language models", "diffusion models", "large language models", "inference-time scaling", "predictor-corrector sampling", "efficient taining"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:44+09:00"
---

# The Diffusion Duality, Chapter II: $\Psi$-Samplers and Efficient Curriculum

## Abstract
Uniform-state discrete diffusion models excel at few-step generation and guidance due to their ability to self-correct, making them preferred over autoregressive or Masked diffusion models in these settings. However, their sampling quality plateaus with ancestral samplers as the number of steps increases. We introduce a family of Predictor-Corrector (PC) samplers for discrete diffusion that generalize prior methods and apply to arbitrary noise processes. When paired with uniform-state diffusion, our samplers outperform ancestral sampling on both language and image modeling, achieving lower generative perplexity at matched unigram entropy on OpenWebText and better FID/IS scores on CIFAR10. Crucially, unlike conventional samplers, our PC methods continue to improve with more sampling steps. **Taken together, these findings call into question the assumption that Masked diffusion is the inevitable future of diffusion-based language modeling.** Beyond sampling, we develop a memory-efficient curriculum for the Gaussian relaxation training phase, reducing training time by 25% and memory by 33% compared to Duo while maintaining comparable perplexity on OpenWebText and LM1B and strong downstream performance. We release code, checkpoints, and a video-tutorial on [https://s-sahoo.github.io/duo-ch2/](https://s-sahoo.github.io/duo-ch2/)

## Metadata
- venue: ICLR
- year: 2026
- authors: Justin Deschenaux, Caglar Gulcehre, Subham Sekhar Sahoo
- arxiv_id: 
- openreview_id: RSIoYWIzaP
- anthology_id: 
- pdf_url: https://openreview.net/pdf/65dec78421c865e339a1d21e62d95fb173cc74a8.pdf
- published: 2026
- keywords: diffusion language models, diffusion models, large language models, inference-time scaling, predictor-corrector sampling, efficient taining
