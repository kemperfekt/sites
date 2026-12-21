---
title: "A review before the rebuild"
description: "Why a review of WuffChat V2 with lessons learned and ADRs stood before the first line of code for V3."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
sourceHash: "33adbf95a36eed92"
machineTranslated: true
---

## Context

WuffChat already existed once, and for version 3 I first wanted to know what I was building on. Version 2 had been running on Scalingo since May 2025, with a state machine as the hard-coded conversation flow and a vector database for the knowledge. An attempt to replace this with self-built agent logic was abandoned in summer 2025, and at the end of 2025 I switched off V2.

When you renovate an old house, you first let an expert inspect what is there: What is carrying the load, what is rotten, and what did not work properly the last time it was rebuilt? Only then does the architect draw up the new plan.

## Approach

That is why the first step was this review, a [Review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2) of V2, in other words a factual look back at the product. Every statement in it refers to the code at tag `v2-final`: what V2 achieved, what it did not, why the agent attempt failed, and what lessons learned follow from that. Claude turned open points into questions for me instead of guessing them.

From the review, on the same day, we built out four pull requests: a `CLAUDE.md` with the goal, MVP definition and guard rails as working rules for the AI, the first six architecture decisions as {{< g "adr" >}}ADRs{{< /g >}} and a CI pipeline with linter and tests.

## Result

By the evening, the foundation was in place: the model runs the conversation instead of a state machine, there is no vector database in the MVP, keys live only on the server, and a {{< g "testset" >}}test set{{< /g >}} with a target of 85 per cent is the measure of quality.

In hindsight, the ADRs paid off fairly quickly, because two of them have changed: WuffChat now runs on my platform fruehlux instead of on Scalingo, and the language model comes from OpenAI instead of Anthropic. Both changes are documented as a new ADR next to the old one, so it remains traceable what changed, when, and why.

In one respect, the picture falls short: a review of a house remains valid for a long time. Decisions for software, by contrast, change quickly, and that is why each one sits in the repository as its own document.

**What I take from this:** A review with evidenced lessons learned prevents a rebuild from repeating the old mistakes. Architecture Decision Records pay off especially when a decision changes, because the old rationale is preserved and the new one explicitly replaces it.
