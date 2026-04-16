---
title: "Masked Diffusion Models as Energy Minimization"
authors: ["Sitong Chen", "Shen Nie", "Jiacheng Sun", "Zijin Feng", "Zhenguo Li", "Ji-Rong Wen", "Chongxuan Li"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "8MHTtHZRFL"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/ef39a95ba77715b13428ae00292067d4179c800f.pdf"
published: "2025"
categories: []
keywords: ["Masked Diffusion Models", "Optimal Transport", "Energy Minimization", "Kinetic Energy", "Few-Step Sampling"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:16+09:00"
---

# Masked Diffusion Models as Energy Minimization

## Abstract
We present a systematic theoretical framework that interprets masked diffusion models (MDMs) as solutions to energy minimization problems in discrete optimal transport. Specifically, we prove that three distinct energy formulations—kinetic, conditional kinetic, and geodesic energy—are mathematically equivalent under the structure of MDMs, and that MDMs minimize all three when the mask schedule satisfies a closed-form optimality condition. This unification not only clarifies the theoretical foundations of MDMs, but also motivates practical improvements in sampling. By parameterizing interpolation schedules via Beta distributions, we reduce the schedule design space to a tractable 2D search, enabling efficient post-training tuning without model modification. Experiments on synthetic and real-world benchmarks demonstrate that our energy-inspired schedules outperform hand-crafted baselines, particularly in low-step sampling settings.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Sitong Chen, Shen Nie, Jiacheng Sun, Zijin Feng, Zhenguo Li, Ji-Rong Wen, Chongxuan Li
- arxiv_id: 
- openreview_id: 8MHTtHZRFL
- anthology_id: 
- pdf_url: https://openreview.net/pdf/ef39a95ba77715b13428ae00292067d4179c800f.pdf
- published: 2025
- keywords: Masked Diffusion Models, Optimal Transport, Energy Minimization, Kinetic Energy, Few-Step Sampling
