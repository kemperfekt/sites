---
title: "From craftsperson to architect"
description: "How do you keep control when AI agents build the software? With Agentic Engineering, guardrails and clear decisions, using fruehlux as an example."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "bdc0950a477d83c1"
machineTranslated: true
---

## Context

If you approve every step, you become the bottleneck yourself. That is how we have worked in fruehlux so far: every step waited for my approval, and I merged every pull request myself. To be fair, I also approved details that I could not really judge. That was not real control, just a feeling of it. The decisions that really shape a platform, on the other hand, got no more attention than a changed line. So when AI agents write the code, control has to come from something other than reading every line.

## Approach

On a building site, the architect does not inspect every brick either. They draw up the plan, define the requirements, and judge whether the building meets them. That is how I now work with Claude: for each task, I set the goal and the frame, approve every architecture decision before anything is built, and judge what comes out of it. In between, the agent works independently. This way of working is called Agentic Engineering.

The frame includes fixed guardrails. Every change has to go through CI, that is, through automated checks and security tests, before it is merged. Only new architecture decisions, additional running costs and changes that could lose data still wait for me. Because nobody can list every risk in advance, there is also a reporting obligation: if a change noticeably increases operational risk, the attack surface or maintenance effort, or if it would be hard to roll back, the agent has to say so of its own accord, and then I decide.

Even a good frame has gaps. That is why we have planned three things to make them visible: a regular comparison between the code and the actual infrastructure (drift detection), monitoring with at least one alert, and a short weekly summary. Every gap we find becomes a new check.

## Result

The new way of working has been agreed and, with its drawbacks, is set out in [ADR-0013](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md). I no longer see every change before it is merged, and the result depends more heavily on how precisely I describe the goal and the frame.

An architect also has to be able to explain their building. That is why I want to be able to answer four questions about every building block: what problem it solves, why it and not the alternative, what its strengths and weaknesses are, and what typically goes wrong.

**What I take from this:** If AI agents develop the software, control shifts from code review to the guardrails: architecture decisions as {{< g "adr" >}}ADRs{{< /g >}}, CI as a {{< g "quality-gate" >}}quality gate{{< /g >}} and a reporting obligation for risks. How good the result is then depends more on the quality of the requirements.
