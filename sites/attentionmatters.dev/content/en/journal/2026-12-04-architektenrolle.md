---
title: "From craftsman to architect"
description: "Why in fruehlux I became an architect with AI agents rather than a developer in dialogue (agentic engineering), and how I still keep control."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "0fd374f361acb5e9"
machineTranslated: true
---

## Context

Anyone who approves every step becomes the bottleneck themselves. In fruehlux I have so far worked like a full-stack developer in dialogue: first understand every technology, discuss every step with Claude, and read and merge every pull request myself. That is how the foundation has been built, and I have learned a great deal. Over time, though, every step waited for me, and to be honest I approved many details that I could not really judge. That was not real control, just a feeling of it.

## Approach

That is why I now work like an architect with my own development team, and that team consists of AI agents. I decide what is built and why, set the goal and framework for each story, and judge the result. The agents decide how it is built. This way of working is called agentic engineering and is set out in [ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md).

Control now means shaping the framework instead of reading lines. CI checks every change with security checks, infrastructure changes only through the pipeline, and a budget alarm limits the costs. Because even a good framework has gaps, a drift check compares code and reality, and every week I get a short summary.

I still do not know many risks today, so there is a duty of care: any change that noticeably increases operational risk, costs, attack surface or maintenance effort, or is hard to reverse, must be reported and waits for my decision. Before any new technology, I must be able to answer four questions: What problem does it solve, why this one and not the alternative, what are the strengths and weaknesses, and what typically goes wrong?

## Result

The pace no longer depends on my free time, and plans that would previously have been too big become feasible. It does not make the role any easier: shaping the framework demands more than simply approving every step, and my specifications have to become more precise, because an agent builds exactly what is written there.

In one respect the architect image falls short: on a building site, they rely on foremen with a trade certificate. AI agents do not have one, so automatic checks replace trust in training here.

**What I take away from this:** In agentic engineering, control shifts from code review to guardrails: CI as {{< g "quality-gate" >}}Quality Gate{{< /g >}}, infrastructure only through the pipeline, drift detection, budget alarms and a reporting obligation for risks. My own task becomes architecture and product ownership, and the quality of the specifications determines the quality of the result.
