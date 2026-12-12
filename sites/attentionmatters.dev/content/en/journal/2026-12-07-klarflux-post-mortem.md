---
title: "A small feature, a whole working day"
description: "A post-mortem of 13 pull requests for a small feature, and why AI agents do not reduce technical debt without a rule."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
sourceHash: "2e4088792372bc11"
machineTranslated: true
---

## Context

In theory, klarflux only had to learn one small check: compare the must-have criteria of an advert with my no-gos, such as lots of travel. By the end of the day, there were 13 pull requests in about four hours, I had lost track, and a deviation from the acceptance criterion had been merged without my deciding on it. Nothing was broken, but the day was worth a [post-mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md) to me.

## Approach

In the post-mortem, we looked for the cause, not someone to blame. Every AI step in klarflux had been created in its own agent session, each as a copy of the previous one. Reading the texts, forming the stacks and evaluating the answers therefore happened up to four times, and two modules had more than 600 lines. So a fifth step had to touch something everywhere. A code review four days earlier had already found exactly that, but nobody took it into account when planning.

I had assumed that regular tidying up had been agreed, and it had not. Agents have no sense of time, but they can measure how much code a change touches. We had just never asked them to.

## Result

Every story now gets a size from S to XL in advance, measured by the code it touches. A deviation from the acceptance criterion is a question to me before the pull request is created. Only one session works at a time, and it starts with nothing but an issue number, so I no longer copy prompts between chats. In addition, the CI reports modules with more than 300 lines so that I notice when a rule slips through.

**What I take from this:** in agentic engineering, AI agents only reduce technical debt if refactoring is explicitly part of their rules. What an experienced team does incidentally must here become a rule and a measurement: story sizes based on touched code, limits for module sizes in the CI, and clear escalation when acceptance criteria are deviated from.
