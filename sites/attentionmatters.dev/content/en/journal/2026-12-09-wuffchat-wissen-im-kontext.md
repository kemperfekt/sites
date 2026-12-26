---
title: "Does an AI need to look up its knowledge?"
description: "Does a chatbot need RAG, or can its knowledge fit in the context? A spike with WuffChat shows the same quality at half the response time, and where the limit lies."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
sourceHash: "49436ddbeab678b5"
machineTranslated: true
---

## Context

A chatbot that is meant to know its way around a specialist area needs access to that knowledge. There are two ways to do this, like in a kitchen: either the whole cookbook lies open next to the hob, or for every dish someone goes to the archive and fetches the right recipe. The second approach is similar to what is known in AI applications as Retrieval-Augmented Generation, or RAG for short. It is worthwhile when the archive is large. But WuffChat’s knowledge base only has 58 entries, so it was unclear whether we needed an archive at all.

## Approach

To clarify this, we built and compared both approaches, in a {{< g "spike" >}}Spike{{< /g >}}, that is, a short experiment for exactly one question. In the first approach, the model reads the whole knowledge base with every answer, which is about 52,000 tokens. In the second, it only sees a directory and fetches the relevant entries using tools. Both ran through the same 15 scenarios twice, and we measured quality, response time and costs.

## Result

With the open cookbook, it was faster, and the result was just as good. A response took just under two seconds at the median; with lookup, it was 3.5 to 3.7 seconds, because each trip to the archive means an extra round with the model.

On quality, both were on a par within the usual variation: 57 and 56 percent of the criteria were met with the full knowledge base, 58 and 51 percent with lookup. The costs were similar too. Those values are still not good. But that was mainly due to the preliminary instructions, not to the way the model gets to its knowledge.

So I decided on the simpler approach, which also does without extra code for lookup. It has two limits, which we have set out in [ADR-009](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md). It only remains economical as long as the provider caches the same opening part of the request every time (Prompt Caching). And if the knowledge base grows beyond about 100,000 tokens, we will ask the question again.

**What I take from this:** For a small, stable knowledge base, the full context with Prompt Caching is simpler and faster than looking things up via Tool Calling. A spike with the same test cases for both variants makes the decision measurable, and a threshold in the {{< g "adr" >}}ADR{{< /g >}} says when it needs to come back to the table.
