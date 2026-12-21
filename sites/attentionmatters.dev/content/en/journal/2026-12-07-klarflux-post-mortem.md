---
title: "A post-mortem on technical debt"
description: "A post-mortem on 13 pull requests for a small feature, and why AI agents do not reduce debt without rules."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
sourceHash: "a0a3e33c6894a4dd"
machineTranslated: true
---

## Context

In theory, klarflux was only supposed to learn one small check: compare the must-have criteria of a listing with my no-gos, such as lots of travel. By the end of the day, it was 13 pull requests in about four hours, I had lost track, and one deviation from the acceptance criterion had been merged without my having decided on it. Nothing was broken, but the day deserved a [Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md).

## Approach

In the post-mortem, we looked for the cause, not a culprit. Each AI step in klarflux had been created in its own agent session, each one a copy of the previous one. As a result, reading the texts, forming the batches and evaluating the responses each happened up to four times, and two modules had more than 600 lines. So a fifth step had to touch something everywhere. A code review four days earlier had found exactly that, but nobody had taken it into account in the planning.

I had assumed that regular tidying up had been agreed, and it had not. It was like a shared flat without a cleaning rota: nobody is to blame, everyone just puts their dishes down for a moment, and before long there is not a clean plate left. Agents have no sense of time, but they can measure how much code a change touches. We had just never asked them to do that.

## Result

Each story now gets a size from S to XL in advance, measured by the code it touches. A deviation from the acceptance criterion is a question to me before the pull request is created. Only one session runs at a time, and it starts with nothing but an issue number, so I no longer copy prompts between chats. In addition, the CI flags modules with more than 300 lines, so I notice when a rule slips through.

One part of the shared-flat analogy falls short: there everyone can see the washing up. In code, the debt only becomes visible when a change has to touch everything, and that is why the CI now measures it.

**What I take away from this:** in agentic engineering, AI agents only reduce technical debt when refactoring is explicitly part of their rules. What an experienced team does almost automatically has to be a rule and a measurement here too: story sizes based on touched code, limits on module size in the CI, and a clear escalation path for deviations from the acceptance criterion.
