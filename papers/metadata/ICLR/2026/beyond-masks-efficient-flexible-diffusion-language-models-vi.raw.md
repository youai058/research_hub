---
title: "Beyond Masks: Efficient, Flexible Diffusion Language Models via Deletion-Insertion Processes"
authors: ["Fangyu Ding", "Ding Ding", "Sijin Chen", "Kaibo Wang", "Peng Xu", "Zijin Feng", "Haoli Bai", "Kai Han", "Youliang Yan", "Binhang Yuan", "Jiacheng Sun"]
venue: "ICLR"
year: 2026
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "VbvXjs5f72"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/b93b40d16572a550e96943992b62f1b20ed76309.pdf"
published: "2026"
categories: []
keywords: ["diffusion language model", "deletion-insertion process", "denoising score entropy"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:24:49+09:00"
---

# Beyond Masks: Efficient, Flexible Diffusion Language Models via Deletion-Insertion Processes

## Abstract
While Masked Diffusion Language Models (MDLMs) relying on token masking and unmasking have shown promise in language modeling, their computational efficiency and generation flexibility remain constrained by the masking paradigm. In this paper, we propose Deletion-Insertion Diffusion language models (DID) that rigorously formulate token deletion and insertion as discrete diffusion processes, replacing the masking and unmasking processes in current MDLMs. DID improves training and inference efficiency by eliminating two major sources of computational overhead in MDLMs: the computations on non-informative 1) $\texttt{\<MASK\>}$ tokens inherent to its paradigm, and 2) $\texttt{\<PAD\>}$ tokens introduced in variable-length settings. Furthermore, DID offers greater flexibility by: 1) natively supporting variable-length sequences without requiring fixed-length padding, and 2) an intrinsic self-correction mechanism during generation due to insertion that dynamically adjusts token positions. To train DID, we design a score-based approach that assigns scores to token insertion operations and derive appropriate training objectives. The objectives involve subsequence counting problems, which we efficiently solve via a parallelized dynamic programming algorithm. Our experiments across fixed and variable-length settings demonstrate the advantage of DID over baselines of MDLMs and existing insertion-based LMs, in terms of modeling performance, sampling quality, and training/inference speed, without any hyperparameter tuning.

## Metadata
- venue: ICLR
- year: 2026
- authors: Fangyu Ding, Ding Ding, Sijin Chen, Kaibo Wang, Peng Xu, Zijin Feng, Haoli Bai, Kai Han, Youliang Yan, Binhang Yuan, Jiacheng Sun
- arxiv_id: 
- openreview_id: VbvXjs5f72
- anthology_id: 
- pdf_url: https://openreview.net/pdf/b93b40d16572a550e96943992b62f1b20ed76309.pdf
- published: 2026
- keywords: diffusion language model, deletion-insertion process, denoising score entropy
