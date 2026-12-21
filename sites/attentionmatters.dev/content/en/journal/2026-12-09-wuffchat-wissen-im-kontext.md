---
title: "All the knowledge at once"
description: "A spike compares knowledge in context with looking things up via a tool (similar to RAG): the same quality, half the response time."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
sourceHash: "a52241edec82e641"
machineTranslated: true
---

## Context

Without a vector database in the MVP, it was open how WuffChat gets to its knowledge. Either the model reads the whole knowledge base with every answer, or it looks up individual entries selectively via a tool, similar to Retrieval-Augmented Generation, or RAG for short. In kitchen terms: either the whole cookbook lies open next to the hob, or for each dish someone goes to the archive and fetches the matching recipe.

## Approach

We clarified this in a {{< g "spike" >}}Spike{{< /g >}}, in other words a short experiment with a fixed time frame for exactly this one question. Variant A gets the whole knowledge base, around 52,000 tokens, in the instructions. Variant B only sees a directory of the 58 entries and fetches the relevant ones using two tools. Both ran twice across 15 scenarios from the {{< g "testset" >}}Testset{{< /g >}}, and we measured quality, response time and cost per conversation.

## Result

The quality was the same within the margin of variation, 57 and 56 per cent versus 58 and 51 per cent. In terms of response time, Variant A was clearly ahead: just under two seconds median versus about 3.7 seconds, because Variant B needs one or two extra rounds for each answer to look things up. Thanks to the prompt cache, the costs were similar for both. However, the cache only lasts a few minutes, so with little traffic almost every conversation starts with a more expensive first call.

We chose Variant A ([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)), because it is faster and does away with any lookup code that someone would have to maintain. The {{< g "adr" >}}ADR{{< /g >}} also says when we will revisit the question: if the knowledge base grows to around 100,000 tokens.

The model reads all the knowledge with every answer. That only works well because the prompt cache reuses the same beginning each time.

**What I take from this:** for a small, stable knowledge base, context stuffing with prompt caching is simpler and faster than RAG or tool calling. A spike with a fixed time frame and a threshold for reassessment in the ADR turn a gut feeling into something measurable.
