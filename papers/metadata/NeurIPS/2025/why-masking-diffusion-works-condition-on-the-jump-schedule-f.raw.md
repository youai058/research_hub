---
title: "Why Masking Diffusion Works: Condition on the Jump Schedule for Improved Discrete Diffusion"
authors: ["Alan Nawzad Amin", "Nate Gruver", "Andrew Gordon Wilson"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "vx6bPQWpmL"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/28ae93df4869d19b9ccf7876a739de5dd89b9fa7.pdf"
published: "2025"
categories: []
keywords: ["Discrete diffusion", "proteins", "language", "masking diffusion", "structure"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:14+09:00"
---

# Why Masking Diffusion Works: Condition on the Jump Schedule for Improved Discrete Diffusion

## Abstract
Discrete diffusion models, like continuous diffusion models, generate high-quality samples by gradually undoing noise applied to datapoints with a Markov process. Gradual generation in theory comes with many conceptual benefits; for example, inductive biases can be incorporated into the noising Markov process. In practice, however, the consistently best performing discrete diffusion model is masking diffusion, which does not denoise gradually. Here we explain the superior performance of masking diffusion by noting that it makes use of a fundamental difference between continuous and discrete Markov processes: discrete Markov processes evolve by discontinuous jumps at a fixed rate and, unlike other discrete diffusion models, masking diffusion builds in the known distribution of jump times and only learns where to jump to. We show that we can similarly bake in the known distribution of jump times into any discrete diffusion model. The resulting models -- schedule-conditioned diffusion (SCUD) -- generalize classical discrete diffusion and masking diffusion. By applying SCUD to models with noising processes that incorporate inductive biases on images, text, and protein data, we build diffusion models that outperform masking.

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Alan Nawzad Amin, Nate Gruver, Andrew Gordon Wilson
- arxiv_id: 
- openreview_id: vx6bPQWpmL
- anthology_id: 
- pdf_url: https://openreview.net/pdf/28ae93df4869d19b9ccf7876a739de5dd89b9fa7.pdf
- published: 2025
- keywords: Discrete diffusion, proteins, language, masking diffusion, structure
