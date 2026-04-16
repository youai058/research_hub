---
title: "MotionAura: Generating High-Quality and Motion Consistent Videos using Discrete Diffusion"
authors: ["Onkar Kishor Susladkar", "Jishu Sen Gupta", "Chirag Sehgal", "Sparsh Mittal", "Rekha Singhal"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "spotlight"
arxiv_id: ""
openreview_id: "bW9fGYo44s"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/45b7da6fce6fc272027212b6c17632d43a4c1530.pdf"
published: "2025"
categories: []
keywords: ["text2video", "VQ-Diffusion", "video Inpainting", "Large scale pretraining"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:04+09:00"
---

# MotionAura: Generating High-Quality and Motion Consistent Videos using Discrete Diffusion

## Abstract
The spatio-temporal complexity of video data presents significant challenges in tasks such as compression, generation, and inpainting. We present four key contributions to address the challenges of spatiotemporal video processing. First, we introduce the 3D Mobile Inverted Vector-Quantization Variational Autoencoder (3D-MBQ-VAE), which combines Variational Autoencoders (VAEs) with masked modeling to enhance spatiotemporal video compression. The model achieves superior temporal consistency and state-of-the-art (SOTA) reconstruction quality by employing a novel training strategy with full frame masking. Second, we present MotionAura, a text-to-video generation framework that utilizes vector-quantized diffusion models to discretize the latent space and capture complex motion dynamics, producing temporally coherent videos aligned with text prompts. Third, we propose a spectral transformer-based denoising network that processes video data in the frequency domain using the Fourier Transform. This method effectively captures global context and long-range dependencies for high-quality video generation and denoising. Lastly, we introduce a downstream task of Sketch Guided Video Inpainting. This task leverages Low-Rank Adaptation (LoRA) for parameter-efficient fine-tuning. Our models achieve SOTA performance on a range of benchmarks.  Our work offers robust frameworks for spatiotemporal modeling and user-driven video content manipulation.

## Metadata
- venue: ICLR
- year: 2025
- authors: Onkar Kishor Susladkar, Jishu Sen Gupta, Chirag Sehgal, Sparsh Mittal, Rekha Singhal
- arxiv_id: 
- openreview_id: bW9fGYo44s
- anthology_id: 
- pdf_url: https://openreview.net/pdf/45b7da6fce6fc272027212b6c17632d43a4c1530.pdf
- published: 2025
- keywords: text2video, VQ-Diffusion, video Inpainting, Large scale pretraining
