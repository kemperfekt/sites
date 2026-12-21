---
title: "From craftsman to architect"
description: "Why I moved from developer in dialogue to architect with AI agents in fruehlux (Agentic Engineering), and how I still keep control."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "51b68b8f6e22f4f7"
machineTranslated: true
---

## Context

If you approve every step, you become the bottleneck yourself. In fruehlux, I had previously worked like a full-stack developer in dialogue: first understand each technology, discuss every step with Claude, and read and merge every pull request myself. That is how the foundation was built, and I learned a lot. Over time, though, every step waited for me, and to be honest I approved many details that I could not really judge. That was not real control, just a feeling of it.

## Approach

So now I work like an architect with my own development team, and that team is made up of AI agents. I decide what is built and why, set the goal and scope for each story, and judge the result. The agents decide how it is built. This way of working is called Agentic Engineering and is described in [ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md).

Control now means shaping the framework rather than reading lines of code. CI checks every change with safety checks, infrastructure changes only through the pipeline, and a budget alert limits the cost. Because even a good framework has gaps, a drift check compares code and reality, and every week I get a short summary.

I still do not know many risks today, so a duty of care applies: any change that noticeably increases operational risk, cost, attack surface, or maintenance effort, or is hard to reverse, must be reported and waits for my decision. Before any new technology, I must be able to answer four questions: What problem does it solve, why this one and not the alternative, what are its strengths and weaknesses, and what typically goes wrong?

## Result

The pace no longer depends on my free time, and things that would once have been too large are now feasible. It does not make the role easier: shaping the framework requires more than simply approving each step, and my guidance has to be more precise because an agent builds exactly what is written there.

There is one place where the architect metaphor falls short: on a building site, they rely on master craftspeople with formal training. AI agents do not have that, so automatic checks replace trust in training here.

**What I take from this:** In Agentic Engineering, control shifts from code review to guardrails: CI as a quality gate, infrastructure only through the pipeline, drift detection, budget alerts, and a reporting duty for risks. My own task becomes architecture and product ownership, and the quality of the brief determines the quality of the result.
