---
title: "Emotional Face-to-Speech"
authors: ["Jiaxin Ye", "Boyuan Cao", "Hongming Shan"]
venue: "ICML"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "EuDlvBqcSm"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/f7381b36e827378f86c5de2f3e34be30e743f59c.pdf"
published: "2025"
categories: []
keywords: ["Generative Model", "Discrete Diffusion Model", "Speech Generation", "Text-to-Speech"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:26+09:00"
---

# Emotional Face-to-Speech

## Abstract
How much can we infer about an emotional voice solely from an expressive face? This intriguing question holds great potential for applications such as virtual character dubbing and aiding individuals with expressive language disorders. Existing face-to-speech methods offer great promise in capturing identity characteristics but struggle to generate diverse vocal styles with emotional expression. In this paper, we explore a new task, termed *emotional face-to-speech*, aiming to synthesize emotional speech directly from expressive facial cues. To that end, we introduce  **DEmoFace**, a novel generative framework that leverages a discrete diffusion transformer (DiT) with curriculum learning, built upon a multi-level neural audio codec. Specifically, we propose multimodal DiT blocks to dynamically align text and speech while tailoring vocal styles based on facial emotion and identity. To enhance training efficiency and generation quality, we further introduce a coarse-to-fine curriculum learning algorithm for multi-level token processing. In addition, we develop an enhanced predictor-free guidance to handle diverse conditioning scenarios, enabling multi-conditional generation and disentangling complex attributes effectively. Extensive experimental results demonstrate that DEmoFace generates more natural and consistent speech compared to baselines, even surpassing speech-driven methods. Demos of DEmoFace are shown at our project https://demoface.github.io.

## Metadata
- venue: ICML
- year: 2025
- authors: Jiaxin Ye, Boyuan Cao, Hongming Shan
- arxiv_id: 
- openreview_id: EuDlvBqcSm
- anthology_id: 
- pdf_url: https://openreview.net/pdf/f7381b36e827378f86c5de2f3e34be30e743f59c.pdf
- published: 2025
- keywords: Generative Model, Discrete Diffusion Model, Speech Generation, Text-to-Speech
