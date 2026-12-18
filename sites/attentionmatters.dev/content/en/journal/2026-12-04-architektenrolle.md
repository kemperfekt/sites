---
title: "I no longer read every pull request"
description: "Why in fruehlux I moved from developer-in-the-loop to architect with AI agents (Agentic Engineering), and how I still keep control."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "5608a243441db31b"
machineTranslated: true
---

## Context

Anyone who approves every step becomes the bottleneck themselves. In fruehlux I had previously worked like a full-stack developer in dialogue: first understanding every technology, discussing every step with Claude, and reading and merging every pull request myself. That is how the foundation was built, and I learnt a lot. Over time, though, every step had to wait for me, and to be honest I approved many details that I could not really assess. That was not real control, just a feeling of it.

## Approach

So now I work like an architect with my own development team, and that team consists of AI agents. I decide what is built and why, set the goal and boundaries for each story, and assess the result. How it is built is up to the agents. This way of working is called Agentic Engineering and is set out in [ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md).

Control now means shaping the framework rather than reading lines of code. CI checks every change with safety checks, infrastructure changes only through the pipeline, and a budget alert limits costs. Because even a good framework has gaps, a drift check compares code and reality, and every week I get a short summary.

I still do not know many risks today, so a duty of care applies: any change that noticeably increases operational risk, cost, attack surface or maintenance effort, or is hard to reverse, must be reported and waits for my decision. Before any new technology, I must be able to answer four questions: What problem does it solve, why this one rather than the alternative, what are its strengths and weaknesses, and what typically goes wrong?

## Outcome

The pace no longer depends on my free time, and plans that would previously have been too big become feasible. It does not make the role easier: shaping the framework requires more than simply approving each step, and my instructions have to become more precise, because an agent will build exactly what is written there.

**What I take away from this:** In Agentic Engineering, control shifts from code review to guardrails: CI as a quality gate, infrastructure only through the pipeline, drift detection, budget alerts and a reporting obligation for risks. The task itself becomes architecture and product ownership, and the quality of the instructions determines the quality of the result.
