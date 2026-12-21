---
title: "All the knowledge at once"
description: "A spike compares knowledge in context with looking things up via a tool (similar to RAG): same quality, half the response time."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
sourceHash: "3af1535e336eef64"
machineTranslated: true
---

## Context

Without a vector database in the MVP, it was open how WuffChat gets to its knowledge. Either the model reads the whole knowledge base with every answer, or it looks up individual entries in a targeted way through a tool, similar to Retrieval-Augmented Generation, or RAG for short. In a kitchen image: either the whole cookbook lies open next to the hob, or for each dish someone goes to the archive and fetches the right recipe.

## Approach

We clarified this in a {{< g "spike" >}}Spike{{< /g >}}, a short experiment with a fixed time frame for exactly this one question. Variant A gets the whole knowledge base of around 52,000 tokens in the instructions. Variant B only sees a directory of the 58 entries and fetches the relevant ones through two tools. Both ran twice across 15 scenarios from the {{< g "testset" >}}test set{{< /g >}}, and we measured quality, response time and cost per conversation.

## Result

The quality was the same within the margin of variation, 57 and 56 per cent versus 58 and 51 per cent. In terms of response time, variant A was clearly ahead: just under two seconds at the median compared with about 3.7 seconds, because variant B needs one or two extra rounds of lookup for each answer. Thanks to the prompt cache, the costs were similar for both. However, the cache only lasts a few minutes, so with little traffic almost every conversation starts with a more expensive first call.

We chose variant A ([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)) because it is faster and does not need any code for lookups that someone would have to maintain. The {{< g "adr" >}}ADR{{< /g >}} also explains when we will ask the question again: if the knowledge base grows to around 100,000 tokens.

There is one place where the kitchen image falls short: a cook does not read the whole book before cooking a dish. The model reads everything with every answer, and that only works well because the prompt cache reuses the same opening every time.

**What I take away from this:** For a small, stable knowledge base, context stuffing with prompt caching is simpler and faster than RAG or tool calling. A Spike with a fixed time frame and a threshold for reassessment in the ADR turn a gut feeling into something measurable.
