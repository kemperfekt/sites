---
title: "A post-mortem on technical debt"
description: "A post-mortem on 13 pull requests for a small feature, and why AI agents do not reduce debt without a rule."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
sourceHash: "17ee9e9b0be3051e"
machineTranslated: true
---

## Context

In truth, klarflux was only meant to learn a small check: compare the must-have criteria for an advert against my exclusion criteria. By the end of the day, there were 13 pull requests in about four hours, several sessions were running in parallel, the overview was gone, and a deviation from the acceptance criterion had been merged without me deciding on it. Nothing was broken, but the day was worth a [post-mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/operations/postmortems/0002-must-have-check-effort-and-overview.md).

## Approach

In the {{< g "post-mortem" >}}post-mortem{{< /g >}}, we looked for the cause, not for someone to blame. Every AI step in klarflux had been created in its own agent session, each one a copy of the previous one. Reading the text, forming the batches, and evaluating the answers therefore happened up to four times, and two modules had more than 600 lines. So a fifth step had to touch something everywhere. A code review four days earlier had found exactly that, but nobody took it into account during planning.

I had assumed that regular tidying up was agreed, and it wasn’t. It was like a shared flat without a cleaning rota: nobody is to blame, everyone only puts their dishes down for a moment, and eventually no plate is clean any more. Agents have no sense of time, but they can measure how much code a change affects. We had just never asked them to.

## Result

From now on, any deviation from the acceptance criterion is a question to me before the pull request exists, and only one session works at a time.

Further measures are planned: every story is to get a size from S to XL in advance, measured by the code it touches. The CI is to report modules with more than 300 lines, so I notice when a rule slips through. And a session is to start with nothing but an issue number, so I no longer copy prompts between chats.

**What I take away from this:** in agentic engineering, AI agents only reduce technical debt when refactoring is explicitly part of their rules. What an experienced team does as a matter of course has to be a rule and a measurement here: story sizes based on touched code, limits for module sizes in CI, and a clear escalation path for deviations from the acceptance criterion.
