---
title: "I no longer read every pull request"
description: "Why in fruehlux I moved from developer-in-dialogue to architect with AI agents (agentic engineering), and how I still keep control."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "0d9674ce2017e3a7"
machineTranslated: true
---

## Context

Anyone who approves every step becomes the bottleneck themselves. In fruehlux, I have so far worked like a full-stack developer in dialogue: first understanding every technology, discussing every step with Claude, and reading and merging every pull request myself. That is how the foundation was built, and I learnt a lot. Over time, though, every step was waiting on me, and to be honest I approved many details that I could not really judge. That was not real control, but only a feeling of it.

## Approach

So now I work like an architect with my own development team, and that team is made up of AI agents. I decide what is built and why, set the goal and the framework for each story, and judge the result. The agents decide how it is built. This way of working is called agentic engineering and is set out in [ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md).

Control now means shaping the framework rather than reading lines. CI checks every change with security checks, infrastructure changes only through the pipeline, and a budget alert limits costs. Because even a good framework has gaps, a drift check compares code and reality, and every week I get a short summary.

Today I still do not know many risks, so a duty of care applies: any change that noticeably increases operational risk, costs, attack surface or maintenance effort, or that is hard to reverse, must be reported and waits for my decision. Before any new technology, I must be able to answer four questions: what problem does it solve, why it and not the alternative, what are its strengths and weaknesses, and what typically goes wrong?

## Result

The pace no longer depends on my free time, and projects that would previously have been too large become feasible. It does not make the role any easier: shaping the framework requires more than approving every step, and my specifications have to become more precise, because an agent builds exactly what is written there.

**What I take away from this:** In agentic engineering, control shifts from code review to guardrails: CI as the quality gate, infrastructure only through the pipeline, drift detection, budget alerts and a duty to report risks. The role itself becomes architecture and product ownership, and the quality of the specifications determines the quality of the result.
