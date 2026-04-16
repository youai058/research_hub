---
title: "Toward Safer Diffusion Language Models: Discovery and Mitigation of Priming Vulnerability"
authors: ["Shojiro Yamabe", "Jun Sakuma"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "ZMzha5gbnF"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/421a72f9b03db66b3340f5287ae8e648d9def4c8.pdf"
published: "2026"
categories: []
keywords: ["safety", "jailbreak", "diffusion language models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:52+09:00"
---

# Toward Safer Diffusion Language Models: Discovery and Mitigation of Priming Vulnerability

## Abstract
Diffusion language models (DLMs) generate tokens in parallel through iterative denoising, which can reduce latency and enable bidirectional conditioning.
However, the safety risks posed by jailbreak attacks that exploit this inference mechanism are not well understood. In this paper, we reveal that DLMs have a critical vulnerability stemming from their iterative denoising process and propose a countermeasure. Specifically, our investigation identifies that if an affirmative token for a harmful query appears at an intermediate step, subsequent denoising can be steered toward a harmful response even in aligned models.
Furthermore, we demonstrate that the vulnerability enables existing optimization-based jailbreak attacks to be applied to MDLMs.
Building on this analysis, we propose a novel safety alignment method tailored to DLMs that trains models to generate safe responses from contaminated intermediate denoising steps containing affirmative tokens. Our experiments indicate that the proposed method significantly mitigates the vulnerability with minimal impact on task performance. Furthermore, our method also improves robustness against conventional jailbreak attacks. Our work underscores the need for DLM-specific safety research.
Our code is available at [https://github.com/mdl-lab/dlm-priming-vulnerability](https://github.com/mdl-lab/dlm-priming-vulnerability).

## Metadata
- venue: ICLR
- year: 2026
- authors: Shojiro Yamabe, Jun Sakuma
- arxiv_id: 
- openreview_id: ZMzha5gbnF
- anthology_id: 
- pdf_url: https://openreview.net/pdf/421a72f9b03db66b3340f5287ae8e648d9def4c8.pdf
- published: 2026
- keywords: safety, jailbreak, diffusion language models
