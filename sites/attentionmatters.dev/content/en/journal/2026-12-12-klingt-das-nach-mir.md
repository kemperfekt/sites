---
title: "Does that sound like me?"
description: "How a tone of voice built from texts written without AI makes AI-assisted blog posts sound like their author."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["attention-matters", "ki", "llm", "tone-of-voice", "schreiben"]
sourceHash: "1d99e9e891f31ca7"
machineTranslated: true
---

Attention matters also means, for me, deciding consciously what I spend my time on. Writing every journal post myself takes hours that I then lack for developing my projects. That is why the posts are created with AI, and so that they still sound like me, we defined a tone of voice.

## Context

The idea was simple: in the chats where we develop code together, in the PRs, the {{< g "adr" >}}ADRs{{< /g >}} and in the repository, everything that happened is documented. From that, the interesting moments can be identified reliably, and Claude writes a post for each moment according to a fixed structure. I selected them and approved each post individually.

That worked, but only halfway. The posts were factually correct, but they sounded mechanical and not like me. For me, style is part of my identity, even if discoverability and relevance remain more important.

## Approach

First, we looked for texts that I had definitely written without AI. That was harder than expected, because many emails and documents from recent years had already been AI-assisted, and only older texts were reliable. One surprise came out of it: my written style is different from my spoken style, and until then we had been basing things on my dictation.

A restorer who adds to a painting first studies the painter’s brushwork, not the motif. From the texts written without AI, we took only the form in the same way, namely structure, sentence construction, imagery and word choice, never the content. From that, a guide emerged with rules, a list of typical AI phrases and a separate review step that asks after writing: Does that sound like me?

Then came three trials on real posts, each before and after. Every passage I marked became a new rule. The first version was too choppy, one verb was ambiguous, technical terms in the title put people off, and “I” and “we” were not clearly separated.

## Result

The posts are now shorter and tell exactly one moment. The title arouses curiosity without using a technical term, and at the end there is a lesson that gives the reader something useful. “I” is me, “we” means Claude and me. Since then, individual approvals are no longer needed: Claude writes and checks every post against the guide, and I afterwards mark what does not sound like me. In this way, the guide stays alive, because it grows with every mark, and my time goes back into the projects.

**What I take away from this:** an LLM captures a personal tone of voice better when it is derived from authentic texts written without AI and recorded as verifiable rules. A review step separated from writing, and human-in-the-loop feedback that turns every deviation into a new rule, keep the guide up to date.
