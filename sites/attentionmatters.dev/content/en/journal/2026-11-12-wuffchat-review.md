---
title: "First the review, then the rebuild"
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci"]
sourceHash: "013af99d8ebec4ca"
machineTranslated: true
---

## Context

WuffChat already existed once before. Version 2 ran from May 2025 on Scalingo, with a
fixed conversation flow, in other words a state machine, and a
vector database for the knowledge. An early attempt to replace that with a hand-built
agent logic was abandoned in summer 2025, and at the end of 2025 I switched off
V2 for cost reasons. For version 3, I wanted to continue in the existing repository,
but first I wanted to know what I was building on.

## Approach

On 12 November, we prepared this in one day across four pull requests. First came a [review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2)
of V2, with every statement linked to the code at tag `v2-final`: what V2 achieved,
what it did not, why the first agent attempt failed, and what lessons learned follow
from that. Claude asked me about any open points as questions rather than guessing them.
After that came the structure for V3 with a `CLAUDE.md`, that is, the working rules for
the AI with the goal, MVP definition and guardrails, then the first six architecture
decisions as ADRs, and finally a CI pipeline with linter and tests.

## Result

By the evening, the foundation was in place: the model leads the conversation instead of a
state machine, there is no vector database in the MVP, keys are kept only on the
server, and a test set is the measure of quality, with a target of at least 85
per cent. The ADRs later proved useful because two of them changed: WuffChat is now
hosted on my own platform fruehlux instead of Scalingo, and the language model comes
from OpenAI instead of Anthropic. Both changes are recorded as new ADRs alongside the old
ones, with reasons, so you can trace what changed when and why.
