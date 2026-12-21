---
title: "From craftsperson to architect"
description: "Why in fruehlux I moved from developer in dialogue to architect with AI agents (Agentic Engineering), and how I still keep control."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "a898e64000f79d3a"
machineTranslated: true
---

## Context

Anyone who approves every step becomes a bottleneck themselves. In fruehlux, I have so far worked like a full-stack developer in dialogue: first understanding each technology, discussing every step with Claude, and reading and merging every pull request myself. That is how the foundation was built, and I learned a lot. Over time, though, every step waited for me, and to be honest I approved many details that I could not really judge. That was not real control, but only the feeling of it.

## Approach

So I now work like an architect with my own development team, and that team consists of AI agents. I decide what is built and why, set the goal and scope for each story, and judge the result. How it is built is up to the agents. This way of working is called Agentic Engineering and is set out in [ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md).

Control now means shaping the framework rather than reading lines of code. CI checks every change with security checks, infrastructure changes only through the pipeline, and a budget alert limits costs. Because even a good framework has gaps, a drift check compares code and reality, and every week I receive a short summary.

I still do not know all the risks today, so a duty of care applies: every change that noticeably increases operational risk, cost, attack surface or maintenance effort, or that is hard to reverse, must be reported and waits for my decision. Before any new technology, I must be able to answer four questions: what problem does it solve, why it rather than the alternative, what are its strengths and weaknesses, and what typically goes wrong?

## Outcome

The pace no longer depends on my free time, and things that would previously have been too large become achievable. It does not make the role any easier: shaping the framework demands more than simply approving each step, and my specifications have to become more precise because an agent builds exactly what is written there.

**What I take away from this:** In Agentic Engineering, control shifts from code review to guardrails: CI as {{< g "quality-gate" >}}Quality Gate{{< /g >}}, infrastructure only through the pipeline, drift detection, budget alerts, and a reporting duty for risks. My own task becomes architecture and product ownership, and the quality of the specifications determines the quality of the result.
