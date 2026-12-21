---
title: "Does this sound like me?"
description: "How a tone of voice based on texts written without AI ensures that AI-assisted blog posts sound like their author."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["attention-matters", "ki", "llm", "tone-of-voice", "schreiben"]
sourceHash: "212a495b8f1f2da4"
machineTranslated: true
---

Attention matters also means, for me, making a conscious choice about what I spend my time on. Writing every journal post myself would take hours that I need for developing my projects. That is why the posts are created with AI, and to make sure they still sound like me, we defined a tone of voice.

## Context

The idea was simple: in the chats where we develop code together, in the PRs, the {{< g "adr" >}}ADRs{{< /g >}} and in the repository, everything that happened is recorded. From that, the interesting moments can be reliably identified, and Claude writes a post for each moment according to a fixed structure. I chose the moments and approved every post individually.

That worked, but only halfway. The posts were factually correct, but they sounded mechanical and not like me. For me, style is part of my identity, even if discoverability and relevance remain more important.

## Approach

First we looked for texts that I knew I had written without AI. That was harder than expected, because many emails and documents from recent years had already been AI-assisted, and only older texts were reliable. That revealed a surprise: my written style is different from my spoken style, and until then we had been working from my dictation.

A restorer adding to a painting first studies the painter’s brushwork, not the subject. From the texts written without AI, we took only the form in the same way: structure, sentence rhythm, imagery and word choice, never the content. From this we created a guide with rules, a list of typical AI phrases and a separate review step that asks after writing: does this sound like me?

Then came three tests on real posts, before and after each one. Every place I marked became a new rule. The first version was too choppy, one verb was ambiguous, technical terms in the title were off-putting, and “I” and “we” were not clearly separated.

## Result

The posts are now shorter and tell exactly one moment. The title is intriguing, without technical jargon, and at the end there is a takeaway that gives the reader something useful. “I” is me, “we” are Claude and me. Since then, there is no longer any need for separate approvals: Claude writes and checks each post against the guide, and afterwards I mark what does not sound like me. That keeps the guide alive, because it grows with every mark, and my time goes back into the projects.

One part of the restorer metaphor falls short: the painter can no longer object. I can, and every mark I make makes the guide more precise.

**What I take from this:** an LLM only captures a personal tone of voice if it is derived from authentic texts written without AI and captured as testable rules. A review step separate from writing, and human-in-the-loop feedback that turns every deviation into a new rule, matter more here than any individual prompt.
