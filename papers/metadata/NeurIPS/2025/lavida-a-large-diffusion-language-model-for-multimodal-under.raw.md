---
title: "LaViDa: A Large Diffusion Language Model for Multimodal Understanding"
authors: ["Shufan Li", "Konstantinos Kallidromitis", "Hritik Bansal", "Akash Gokul", "Yusuke Kato", "Kazuki Kozuka", "Jason Kuen", "Zhe Lin", "Kai-Wei Chang", "Aditya Grover"]
venue: "NeurIPS"
year: 2025
venue_class: "whitelist"
presentation_type: "spotlight"
arxiv_id: ""
openreview_id: "6WnBITpnzD"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/7188220a23804bd213c39d34e97c8a0f48e4dc02.pdf"
published: "2025"
categories: []
keywords: ["multi-modality", "vision-language models", "large language models", "diffusion language models"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:13+09:00"
---

# LaViDa: A Large Diffusion Language Model for Multimodal Understanding

## Abstract
Modern Vision-Language Models (VLMs) can solve a wide range of tasks requiring visual reasoning. In real-world scenarios, desirable properties for VLMs include fast inference and controllable generation (e.g., constraining outputs to adhere to a desired format). However, existing autoregressive (AR) VLMs like LLaVA struggle in these aspects. Discrete diffusion models (DMs) offer a promising alternative, enabling parallel decoding for faster inference and bidirectional context for controllable generation through text-infilling. While effective in language-only settings, DMs' potential for multimodal tasks is underexplored. We introduce LaViDa, a family of VLMs built on DMs. We build LaViDa by equipping DMs with a vision encoder and jointly fine-tune the combined parts for multimodal instruction following.  To address challenges encountered, LaViDa incorporates novel techniques such as complementary masking for effective training, prefix KV cache for efficient inference, and timestep shifting for high-quality sampling. Experiments show that LaViDa  achieves competitive or superior performance to AR VLMs on multi-modal benchmarks such as MMMU, while offering unique advantages of DMs, including flexible speed-quality tradeoff, controllability, and bidirectional reasoning. On COCO captioning, LaViDa surpasses Open-LLaVa-Next-8B by +4.1 CIDEr with 1.92x speedup. On bidirectional tasks, it achieves +59% improvement on Constrained Poem Completion. These results demonstrate LaViDa as a strong alternative to AR VLMs. Code and models is available at https://github.com/jacklishufan/LaViDa

## Metadata
- venue: NeurIPS
- year: 2025
- authors: Shufan Li, Konstantinos Kallidromitis, Hritik Bansal, Akash Gokul, Yusuke Kato, Kazuki Kozuka, Jason Kuen, Zhe Lin, Kai-Wei Chang, Aditya Grover
- arxiv_id: 
- openreview_id: 6WnBITpnzD
- anthology_id: 
- pdf_url: https://openreview.net/pdf/7188220a23804bd213c39d34e97c8a0f48e4dc02.pdf
- published: 2025
- keywords: multi-modality, vision-language models, large language models, diffusion language models
