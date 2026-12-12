---
title: "All the knowledge at once"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr"]
sourceHash: "a086c5d1a56e59a5"
machineTranslated: true
---

## Context

One guardrail for V3 was not to use a vector database in the MVP. What was still open,
though, was how WuffChat would then get to its knowledge: either the model reads the
entire knowledge base with every answer, or it looks up individual entries in a targeted
way using a tool, similar to Retrieval-Augmented Generation, or RAG.

## Approach

We clarified this in a spike, a short experiment meant to answer only this one
question. Variant A gets the whole knowledge base with about 52,000 tokens in the
instructions. Variant B only sees a directory of the 58 entries and fetches the
relevant ones using two tools. Both ran twice across 15 scenarios from the test set,
and we measured quality, response time and cost per conversation.

## Result

Quality was effectively the same within the margin of variation: 57 and 56 per cent
versus 58 and 51 per cent. Variant A responded in a median time of just under two
seconds, while Variant B took about 3.7 seconds because it needs one or two extra
rounds of look-up for each answer. Thanks to the prompt cache, costs were around two
cents per conversation for both. However, the cache only lasts a few minutes, so with
little traffic almost every conversation starts with a more expensive first call of
about four cents.

We chose Variant A
([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)),
because it is faster and does without lookup code that would need maintaining. The
decision also says when we will check it again: once the knowledge base grows beyond
about 100,000 tokens.
