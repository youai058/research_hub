---
title: "Wide-In, Narrow-Out: Revokable Decoding for Efficient and Effective DLLMs"
authors: ["Feng Hong", "Geng Yu", "Yushi Ye", "Haicheng Huang", "Huangjie Zheng", "Ya Zhang", "Yanfeng Wang", "Jiangchao Yao"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "XtLQHlNLxy"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/5e5197ff329f6ac43aaa28bc0a6a0acc44052e15.pdf"
published: "2026"
categories: []
keywords: ["Diffusion LLM", "Efficient Inference"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:58+09:00"
---

# Wide-In, Narrow-Out: Revokable Decoding for Efficient and Effective DLLMs

## Abstract
Diffusion Large Language Models (DLLMs) have emerged as a compelling alternative to Autoregressive models, designed for fast parallel generation. However, existing DLLMs are plagued by a severe quality-speed trade-off, where faster parallel decoding leads to significant performance degradation. We attribute this to the irreversibility of standard decoding in DLLMs, which is easily polarized into the wrong decoding direction along with early error context accumulation. To resolve this, we introduce Wide-In, Narrow-Out (WINO), a training-free decoding algorithm that enables revokable decoding in DLLMs. WINO employs a parallel draft-and-verify mechanism, aggressively drafting multiple tokens while simultaneously using the model's bidirectional context to verify and re-mask suspicious ones for refinement. Verified in open-source DLLMs like LLaDA and MMaDA, WINO is shown to decisively improve the quality-speed trade-off. For instance, on the GSM8K math benchmark, it accelerates inference by 6 while improving accuracy by 2.58%; on Flickr30K captioning, it achieves a 10 speedup with higher performance. More comprehensive experiments are conducted to demonstrate the superiority and provide an in-depth understanding of WINO.

## Metadata
- venue: ICLR
- year: 2026
- authors: Feng Hong, Geng Yu, Yushi Ye, Haicheng Huang, Huangjie Zheng, Ya Zhang, Yanfeng Wang, Jiangchao Yao
- arxiv_id: 
- openreview_id: XtLQHlNLxy
- anthology_id: 
- pdf_url: https://openreview.net/pdf/5e5197ff329f6ac43aaa28bc0a6a0acc44052e15.pdf
- published: 2026
- keywords: Diffusion LLM, Efficient Inference
