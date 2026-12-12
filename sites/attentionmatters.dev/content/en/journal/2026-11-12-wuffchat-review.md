---
title: "First look back, then rebuild"
description: "Why a review of WuffChat V2, with lessons learned and ADRs, came before the first line of code for V3."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
sourceHash: "6591216f29b89cf4"
machineTranslated: true
---

## Context

WuffChat already existed once, and for version 3 I first wanted to know what I was building on. Version 2 had run on Scalingo from May 2025, with a state machine as a hard-coded conversation flow and a vector database for knowledge. An attempt to replace that with a self-built agent logic was abandoned in summer 2025, and at the end of 2025 I switched off V2 for cost reasons.

## Approach

So the starting point was a [review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2) of V2, in other words a factual look back at the product. Every statement in it refers to the code at tag `v2-final`: what V2 achieved, what it did not, why the agent attempt failed, and what lessons learned follow from that. Claude turned open points into questions for me, rather than guessing them.

On the basis of that review, we built things on the same day in four pull requests: a `CLAUDE.md` with the goal, MVP definition and guardrails as working rules for the AI, the first six architecture decisions as ADRs, and a CI pipeline with linter and tests.

## Result

By the evening, the foundation was in place: the model runs the conversation instead of a state machine, there is no vector database in the MVP, keys are stored only on the server, and a test set with a target of 85 per cent is the benchmark for quality.

In hindsight, the ADRs paid off fairly quickly, because two of them have changed: WuffChat now runs on my platform fruehlux instead of Scalingo, and the language model comes from OpenAI instead of Anthropic. Both changes exist as new ADRs alongside the old ones, so it remains traceable what changed, when, and why.

**What I take from this:** A review with evidenced lessons learned prevents a rebuild from repeating the old mistakes. Architecture Decision Records pay off especially when a decision changes, because the old reasoning is preserved and the new one explicitly replaces it.
