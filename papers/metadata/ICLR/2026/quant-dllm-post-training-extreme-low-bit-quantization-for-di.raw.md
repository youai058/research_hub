---
title: "Quant-dLLM: Post-Training Extreme Low-Bit Quantization for Diffusion Large Language Models"
authors: ["Tianao Zhang", "Zhiteng Li", "Xianglong Yan", "Haotong Qin", "Yong Guo", "Yulun Zhang"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "HD7tuVakmR"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/09f05010623c3c817b6c3987422c351da1c3d035.pdf"
published: "2026"
categories: []
keywords: ["Difussion-LLM", "Quantization"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:57+09:00"
---

# Quant-dLLM: Post-Training Extreme Low-Bit Quantization for Diffusion Large Language Models

## Abstract
Diffusion large language models (dLLMs), which offer bidirectional context and flexible masked-denoising generation, are emerging as a compelling alternative to autoregressive (AR) LLMs. However, like AR LLMs, their model sizes continue to grow, motivating weight compression for deployment. Although post-training quantization (PTQ) is effective for AR LLMs, directly transferring it to dLLMs at 2-bit leads to unsatisfactory performance. To tackle these challenges, we propose Quant-dLLM, an ultra-low-bit PTQ framework tailored to dLLMs. Since masked-denoising activations in dLLMs differ from the fully visible signals assumed by standard PTQ methods, we introduce Masked Calibration Simulation (MCS) to align calibration with the timestep-dependent masking, which yields more reliable calibrations. Moreover, we propose a Data-aware Any-order Quantizer (DAQ) that learns ultra-low-bit weight representations via an optimization algorithm. It performs iterative approximation guided by our simulated calibration data. In addition, under a strict 2-bit budget, we introduce Adaptive Blockwise Mixed Precision (ABMP), a sensitivity-based precision allocation scheme that adaptively assigns bit width across channel groups. When restricted to 2-bit precision, Quant-dLLM consistently achieves higher accuracy than state-of-the-art (SOTA) AR-transfer PTQ methods on dLLMs. We will release the code and models soon.

## Metadata
- venue: ICLR
- year: 2026
- authors: Tianao Zhang, Zhiteng Li, Xianglong Yan, Haotong Qin, Yong Guo, Yulun Zhang
- arxiv_id: 
- openreview_id: HD7tuVakmR
- anthology_id: 
- pdf_url: https://openreview.net/pdf/09f05010623c3c817b6c3987422c351da1c3d035.pdf
- published: 2026
- keywords: Difussion-LLM, Quantization
