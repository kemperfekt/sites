---
title: "A review before the rebuild"
description: "Why a review of WuffChat V2, with lessons learned and ADRs, came before the first line of code for V3."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
sourceHash: "06a828c5202cd595"
machineTranslated: true
---

## Context

WuffChat had already existed once, and for version 3 I first wanted to know what I was building on. Version 2 had been running on Scalingo since May 2025, with a state machine as the hard-coded conversation flow and a vector database for knowledge. An attempt to replace this with a self-built agent logic was abandoned in summer 2025, and I switched off V2 at the end of 2025.

If you rebuild an old house, you first have a surveyor inspect the existing structure: what is load-bearing, what is rotten, and what had already gone wrong in the last rebuild? Only then does the architect draw up the new plan.

## Approach

So the starting point was this review, a [review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2) of V2, in other words a factual look back at the product. Every statement in it refers to the code at tag `v2-final`: what V2 achieved, what it did not, why the agent attempt failed, and which lessons learned follow from that. Claude turned open points into questions for me rather than guessing.

On the same day, we built on top of the review in four pull requests: a `CLAUDE.md` with goals, MVP definition and guardrails as working rules for the AI, the first six architecture decisions as {{< g "adr" >}}ADRs{{< /g >}}, and a CI pipeline with linter and tests.

## Result

By the evening, the foundation was in place: the model runs the conversation instead of a state machine, there is no vector database in the MVP, keys only live on the server, and a {{< g "testset" >}}test set{{< /g >}} with a target of 85 per cent is the benchmark for quality.

In hindsight, the ADRs paid off quite quickly, because two of them have changed: WuffChat now runs on my platform fruehlux instead of Scalingo, and the language model comes from OpenAI instead of Anthropic. Both changes exist as new ADRs alongside the old ones, so it remains traceable what changed, when, and why.

**What I take from this:** a review with documented lessons learned prevents a rebuild from repeating the old mistakes. Architecture Decision Records pay off above all when a decision changes, because the old rationale is preserved and the new one explicitly replaces it.
