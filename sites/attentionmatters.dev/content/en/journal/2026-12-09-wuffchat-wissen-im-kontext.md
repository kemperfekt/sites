---
title: "All the knowledge at once"
description: "A spike compares knowledge in context with looking it up via a tool (similar to RAG): same quality, half the response time."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
sourceHash: "ac66c96ff425120a"
machineTranslated: true
---

## Context

Without a vector database in the MVP, it was open how WuffChat gets to its knowledge. Either the model reads the whole knowledge base with every answer, or it looks up individual entries in a targeted way through a tool, similar to Retrieval-Augmented Generation, or RAG for short. In kitchen terms: either the whole cookbook lies open next to the hob, or for each dish someone goes to the archive and fetches the right recipe.

## Approach

We clarified this in a spike, meaning a short experiment with a fixed time frame for exactly this one question. Variant A gets the whole knowledge base of around 52,000 tokens in the instructions. Variant B sees only a directory of the 58 entries and fetches the relevant ones through two tools. Both ran twice across 15 scenarios from the test set, and we measured quality, response time and cost per conversation.

## Result

Quality was the same within the margin of variation, 57 and 56 per cent compared with 58 and 51 per cent. On response time, Variant A was clearly ahead: just under two seconds median compared with about 3.7 seconds, because Variant B needs one or two extra rounds of lookup for each answer. Thanks to the prompt cache, the costs were similar for both. The cache only lasts a few minutes, though, so when traffic is low almost every conversation starts with a more expensive first call.

We chose Variant A ([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)), because it is faster and does without any code for lookups that someone would have to maintain. The ADR also says when we will revisit the question: once the knowledge base grows to around 100,000 tokens.

One part of the kitchen picture falls short: a chef does not read the whole book before cooking a dish. The model reads everything with every answer, and that only works well because the prompt cache reuses the same beginning each time.

**What I take away from this:** For a small, stable knowledge base, context stuffing with prompt caching is simpler and faster than RAG or tool calling. A spike with a fixed time frame and a threshold for reassessment in the ADR turn a gut feeling into something measurable.
