---
title: "A post-mortem about technical debt"
description: "A post-mortem on 13 pull requests for a small feature, and why AI agents do not pay down debt without a rule."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
sourceHash: "fcb1f66d024054e4"
machineTranslated: true
---

## Context

At first, klarflux was only meant to learn a small check: compare the must-have criteria in an advert with my no-gos, such as lots of travel. By the end of the day, it had become 13 pull requests in about four hours, I had lost track, and a deviation from the acceptance criterion had been merged without me deciding on it. Nothing was broken, but the day deserved a [post-mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md).

## Approach

In the {{< g "post-mortem" >}}post-mortem{{< /g >}}, we looked for the cause, not a culprit. Every AI step in klarflux had been created in its own agent session, each one a copy of the previous. As a result, reading the texts, building the queues, and evaluating the answers happened up to four times, and two modules had grown to more than 600 lines each. So a fifth step had to touch something everywhere. A code review four days earlier had found exactly that, but nobody had taken it into account during planning.

I had assumed that regular tidying up had been agreed, but it hadn’t. It was like a shared flat without a cleaning rota: no one is to blame, everyone just puts their dishes down for a moment, and sooner or later there isn’t a clean plate left. Agents have no sense of time, but they can measure how much code a change touches. We had just never asked them to.

## Result

Each story now gets a size from S to XL in advance, measured by the code it touches. A deviation from the acceptance criterion becomes a question for me before the pull request is created. Only one session runs at a time, and it starts with nothing but an issue number, so I no longer copy prompts between chats. In addition, the CI reports modules with more than 300 lines, so I notice when a rule slips through.

There is one place where the flat metaphor falls short: there, everyone can see the washing-up. In code, the debt only becomes visible when a change has to touch things everywhere, which is why the CI now measures it.

**What I take away from this:** in agentic engineering, AI agents only pay down technical debt if refactoring is explicitly part of their rules. What an experienced team does as a matter of course has to be a rule and a measurement here: story sizes based on the code touched, limits for module sizes in the CI, and a clear escalation when acceptance criteria are deviated from.
