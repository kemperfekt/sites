---
title: "Does this sound like me?"
description: "How a tone of voice based on texts written without AI makes AI-assisted blog posts sound like their author."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["attention-matters", "ki", "llm", "tone-of-voice", "schreiben"]
sourceHash: "bf8d73ce06053d77"
machineTranslated: true
---

Attention matters also means, for me, deciding deliberately what I spend my time on. Writing every Journal post myself takes hours that I then miss for developing my projects. That is why the posts are created with AI, and so that they still sound like me, we defined a tone of voice.

## Context

The idea was simple: in the chats where we develop code together, in the PRs, the ADRs and the repository, everything that happened is documented. From that, the interesting moments can be identified reliably, and Claude writes a post for each moment following a fixed structure. I chose the moments and approved each post individually.

That worked, but only half way. The posts were factually correct, but they sounded mechanical and not like me. For me, style is part of my identity, even if discoverability and relevance remain more important.

## Approach

First, we looked for texts that I had definitely written without AI. That was harder than expected, because many emails and documents from recent years had already been AI-assisted, and only older texts were reliable. One surprise came out of that: my written style is different from my spoken one, and until then we had been orienting ourselves by my dictation.

From the texts written without AI, we only took the form, that is structure, sentence construction, imagery and word choice, never the content. This resulted in a guide with rules, a list of typical AI phrases and a separate review step that asks after writing: Does this sound like me?

Then came three tests on real posts, each before and after. Every place I marked became a new rule. The first version was too choppy, one verb was misleading, technical terms in the title put people off, and “I” and “we” were not kept properly separate.

## Result

The posts are now shorter and tell exactly one moment. The title is intriguing without a technical term, and at the end there is a lesson that gives the reader something useful. “I” is me, “we” is Claude and me. Since then, individual approvals are no longer needed: Claude writes and checks every post against the guide, and I mark afterwards what does not sound like me. That keeps the guide alive, because it grows with every mark, and my time goes back into the projects.

**What I take away from this:** A LLM only gets a personal tone of voice right if it is derived from authentic texts written without AI and recorded as verifiable rules. A review step separated from writing, and human-in-the-loop feedback that turns every deviation into a new rule, matter more than any single prompt.
