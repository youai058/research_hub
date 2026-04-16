---
title: "Diffusion Language Model Knows the Answer Before It Decodes"
authors: ["Pengxiang Li", "Yefan Zhou", "Dilxat Muhtar", "Lu Yin", "Shilin Yan", "Li Shen", "Yi Liang", "Soroush Vosoughi", "Shiwei Liu"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "oral"
arxiv_id: ""
openreview_id: "g88nt4ieTG"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/2c85d36569105e62391aeb39300f8c19c4825ba6.pdf"
published: "2026"
categories: []
keywords: ["diffusion language model", "discrete"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:42+09:00"
---

# Diffusion Language Model Knows the Answer Before It Decodes

## Abstract
Diffusion language models (DLMs) have recently emerged as an alternative to autoregressive approaches, offering parallel sequence generation and flexible token orders. However, their inference remains slower than that of autoregressive models, primarily due to the cost of bidirectional attention and the large number of refinement steps required for high-quality outputs.
In this work, we highlight and leverage an overlooked property of DLMs—**early answer convergence**: in many cases, the correct answer can be internally identified by half steps before the final decoding step, under both semi-autoregressive and random remasking schedules. 
For example, on GSM8K and MMLU, up to 97\% and 99\% of instances, respectively, can be decoded correctly using only half of the refinement steps.
Building on this observation, we introduce **Prophet**, a training-free fast decoding paradigm that enables **early commit decoding**. Specifically, Prophet dynamically decides whether to continue refinement or to go "all-in" (i.e. decode all remaining tokens in one step), using the confidence gap between the top-2 prediction candidates as the criterion. It integrates seamlessly into existing DLM implementations, incurs negligible overhead, and requires no additional training.
Empirical evaluations on LLaDA-8B and Dream-7B across multiple tasks show that Prophet reduces the number of decoding steps by up to 3.4$\times$ while preserving high generation quality, and yields additional speedups when combined with existing acceleration methods.
These results recast DLM decoding as a problem of *when to stop sampling*, and demonstrate that early answer convergence provides a simple yet powerful mechanism for accelerating DLMs on reasoning, code, and planning tasks with identifiable answer regions. Our code is available at \url{https://github.com/pixeli99/Prophet}.

## Metadata
- venue: ICLR
- year: 2026
- authors: Pengxiang Li, Yefan Zhou, Dilxat Muhtar, Lu Yin, Shilin Yan, Li Shen, Yi Liang, Soroush Vosoughi, Shiwei Liu
- arxiv_id: 
- openreview_id: g88nt4ieTG
- anthology_id: 
- pdf_url: https://openreview.net/pdf/2c85d36569105e62391aeb39300f8c19c4825ba6.pdf
- published: 2026
- keywords: diffusion language model, discrete
