---
title: "A post-mortem on technical debt"
description: "A post-mortem on 13 pull requests for a small feature, and why AI agents do not reduce debt without rules."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
sourceHash: "a26ea4c27dc1cc0b"
machineTranslated: true
---

## Context

Really, klarflux only needed to learn one small check: compare the must-have criteria of a listing with my no-gos, such as a lot of travel. By the end of the day, it had turned into 13 pull requests in about four hours, I had lost track, and one deviation from the acceptance criterion had been merged without me deciding on it. Nothing was broken, but the day was worth a [Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/operations/postmortems/0002-must-have-check-effort-and-overview.md) to me.

## Approach

In the {{< g "post-mortem" >}}Post-Mortem{{< /g >}} we looked for the cause, not a culprit. Every AI step in klarflux had been created in its own agent session, each one a copy of the previous one. Reading the texts, forming the batches, and evaluating the answers therefore happened up to four times, and two modules had over 600 lines. So a fifth step had to touch something everywhere. A code review four days earlier had found exactly that, but nobody took it into account when planning.

I had assumed that regular tidying up was agreed, and it was not. It was like a shared flat without a cleaning rota: nobody is to blame, everyone just puts their dishes down for a moment, and eventually no plate is clean anymore. Agents have no sense of time, but they can measure how much code a change touches. We had simply never asked them to.

## Outcome

Each story now gets a size from S to XL in advance, measured by the code it touches. Any deviation from the acceptance criterion is a question for me before the pull request is created. Only one session ever works at a time, and it starts with nothing but an issue number, so I no longer copy prompts between chats. In addition, the CI reports modules with more than 300 lines, so I notice when a rule slips through.

**What I take from this:** In agentic engineering, AI agents only reduce technical debt if refactoring is explicitly part of their rules. What an experienced team does along the way must here be a rule and a measurement: story sizes based on touched code, limits for module sizes in the CI, and a clear escalation path for deviations from the acceptance criterion.
