---
title: "A report before the rebuild"
description: "Why a review of WuffChat V2 with lessons learned and ADRs came before the first line of code for V3."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
sourceHash: "c40c51c9f18d5bf4"
machineTranslated: true
---

## Context

WuffChat already existed once, and for version 3 I wanted to know first what I was building on. Version 2 had been running on Scalingo since May 2025, with a state machine as a hard-coded conversation flow and a vector database for knowledge. An attempt to replace that with a self-built agent logic was abandoned in summer 2025, and at the end of 2025 I switched off V2.

If you renovate an old house, you first let a surveyor inspect the existing structure: what is still sound, what is in poor condition, and what already failed during the last rebuild? Only after that does the architect draw up the new plan.

## Approach

That is why I started with this report, a [review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2) of V2, in other words a factual retrospective on the product. Every statement in it refers to the code at tag `v2-final`: what V2 achieved, what it did not, why the agent attempt failed, and what lessons learned follow from that. Claude turned open points into questions for me instead of guessing them.

On the basis of the review, we built four pull requests on the same day: a `CLAUDE.md` with the goal, MVP definition and guardrails as working rules for the AI, the first six architecture decisions as ADRs, and a CI pipeline with linter and tests.

## Result

By the evening, the foundation was in place: the model runs the conversation instead of a state machine, there is no vector database in the MVP, keys are stored only on the server, and a test set with a target of 85 per cent is the benchmark for quality.

In retrospect, the ADRs paid off quite quickly, because two of them have changed: WuffChat now runs on my fruehlux platform instead of Scalingo, and the language model comes from OpenAI instead of Anthropic. Both changes appear as new ADRs alongside the old ones, so it remains traceable what changed, when, and why.

There is one place where the comparison falls short: a report on a house remains valid for a long time. Decisions for software, on the other hand, change quickly, and that is why each one is kept as its own document in the repository.

**What I take away from this:** A review with documented lessons learned prevents a rebuild from repeating the old mistakes. Architecture Decision Records are especially worthwhile when a decision changes, because the old reasoning is preserved and the new one explicitly replaces it.
