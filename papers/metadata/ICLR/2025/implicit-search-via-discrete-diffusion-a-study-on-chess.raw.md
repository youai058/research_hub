---
title: "Implicit Search via Discrete Diffusion: A Study on Chess"
authors: ["Jiacheng Ye", "Zhenyu Wu", "Jiahui Gao", "Zhiyong Wu", "Xin Jiang", "Zhenguo Li", "Lingpeng Kong"]
venue: "ICLR"
year: 2025
venue_class: "whitelist"
presentation_type: "poster"
arxiv_id: ""
openreview_id: "A9y3LFX4ds"
anthology_id: ""
pdf_url: "https://openreview.net/pdf/c5a3c7c5ac833a90553d9202ade6d681df36d8a2.pdf"
published: "2025"
categories: []
keywords: ["discrete diffusion model", "search", "planning", "chess", "MCTS"]
venue_source: "openreview"
hunter_fetched: "2026-04-16T21:25:08+09:00"
---

# Implicit Search via Discrete Diffusion: A Study on Chess

## Abstract
In the post-AlphaGo era, there has been a renewed interest in search techniques such as Monte Carlo Tree Search (MCTS), particularly in their application to Large Language Models (LLMs).
This renewed attention is driven by the recognition that current next-token prediction models often lack the ability for long-term planning. Is it possible to instill search-like abilities within the models to enhance their planning abilities without relying on explicit search? We propose DiffuSearch , a model that does \textit{implicit search} by looking into the future world via discrete diffusion modeling. We instantiate DiffuSearch on a classical board game, Chess, where explicit search is known to be essential. Through extensive controlled experiments, we show DiffuSearch outperforms both the searchless and explicit search-enhanced policies. Specifically, DiffuSearch outperforms the one-step policy by 19.2\% and the MCTS-enhanced policy by 14\% on action accuracy. Furthermore, DiffuSearch demonstrates a notable 30\% enhancement in puzzle-solving abilities compared to explicit search-based policies, along with a significant 540 Elo increase in game-playing strength assessment. These results indicate that implicit search via discrete diffusion is a viable alternative to explicit search over a one-step policy. All codes are publicly available at \href{https://github.com/HKUNLP/DiffuSearch}{https://github.com/HKUNLP/DiffuSearch}.

## Metadata
- venue: ICLR
- year: 2025
- authors: Jiacheng Ye, Zhenyu Wu, Jiahui Gao, Zhiyong Wu, Xin Jiang, Zhenguo Li, Lingpeng Kong
- arxiv_id: 
- openreview_id: A9y3LFX4ds
- anthology_id: 
- pdf_url: https://openreview.net/pdf/c5a3c7c5ac833a90553d9202ade6d681df36d8a2.pdf
- published: 2025
- keywords: discrete diffusion model, search, planning, chess, MCTS
