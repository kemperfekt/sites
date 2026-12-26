---
title: "A review before the rebuild"
description: "Why a review of WuffChat V2, with lessons learned and ADRs, came before the first line of code for V3."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
sourceHash: "742c697dab535123"
machineTranslated: true
---

## Context

WuffChat already existed once, and for version 3 I first wanted to know what I was building on. Version 2 had been running on Scalingo since May 2025, with a state machine as a hard-coded conversation flow and a vector database for the knowledge. An attempt to replace this with a self-built agent logic was abandoned in summer 2025, and at the end of 2025 I switched off V2.

If you are renovating an old house, you first let an inspector go through the existing fabric: what is load-bearing, what is rotten, and what already did not work in the last renovation? Only then does the architect draw up the new plan.

## Approach

So it all began with this inspection, a [review](https://github.com/attentionmatters-dev/dogbot#state-and-lessons-learned-of-v2) of V2, in other words a factual look back at the product. Where possible, the statements in it refer to the code at tag `v2-final`: what V2 achieved, what it did not, why the agent attempt failed, and which lessons learned follow from that. Claude turned the open points into questions for me instead of guessing them.

On the basis of the review, we opened three pull requests on the same day: a `CLAUDE.md` with the goal, MVP definition and guardrails as working rules for the AI, the first six architecture decisions as {{< g "adr" >}}ADRs{{< /g >}} and a CI pipeline with linter and tests.

## Result

By the evening, the foundation was in place, first in the form of decisions: the model is to lead the conversation instead of a state machine, no vector database is planned for the MVP, keys belong on the server only, and a {{< g "testset" >}}test set{{< /g >}} with a target of 85 per cent will be the benchmark for quality.

Looking back, the ADRs paid for themselves quite quickly, because two of them changed in December: WuffChat now runs on my platform fruehlux instead of on Scalingo, and the language model comes from OpenAI instead of Anthropic. Both changes stand as new ADRs next to the old ones, so it remains traceable what changed, when, and why.

**What I take away from this:** A review with documented lessons learned helps to avoid repeating old mistakes during a rebuild. Architecture Decision Records pay off above all when a decision changes, because the old reasoning is preserved and the new one explicitly replaces it.
