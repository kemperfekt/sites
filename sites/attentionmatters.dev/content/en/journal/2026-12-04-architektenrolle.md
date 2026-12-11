---
title: "I no longer read every pull request"
date: 2026-12-04
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
sourceHash: "03e680ad07c30423"
machineTranslated: true
---

## How I have worked so far

In fruehlux, I have so far played the role of a full-stack developer in dialogue. Before I used a technology, I wanted to have understood it completely. I discussed every implementation step with Claude, and I read and merged every pull request myself. That is how the foundation was built, and I learnt a lot along the way.

## What made me rethink it

Over time, I realised that I was the bottleneck. Every step waited for me. And if I am honest, I approved many details that I could not really judge individually. That was not real control, just a feeling of it.

Then there was a question I kept asking myself: is it still up to date to learn every technology in detail before using it? The tools change faster than I can learn them. What remains are the concepts and how the building blocks fit together.

## My new role

That is why I now work like an architect with my own development team, and that team is made up of AI agents. I decide what is built and why. For each story, I set the goal and the framework. And I assess the results. The agents decide how it is built. There is a name for this way of working since this year: Agentic Engineering. For me, it is a mix of architect, product owner and development lead.

I have set this out in
[ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/content/adr/0013-owner-as-architect-agentic-delivery.md).

## How I keep control

For me, control no longer means reading every line. I design the framework: CI checks every change with security checks, infrastructure only changes through the pipeline, and a budget alert limits the costs. Because even a good framework has gaps, I want to notice if something slips through: a drift check compares code and reality, monitoring raises an alarm, and every week I get a short summary of the changes.

I still do not know many risks today, so I cannot list them in advance either. That is why one principle applies: any change that noticeably increases operational risk, costs, attack surface, complexity or testing effort, or is hard to reverse, must be reported, even if no one has named that risk beforehand. Such changes wait for my decision. I understand that as the duty of care in my new role.

I still approve architecture decisions myself. Before a new technology is added, I need to be able to answer four questions: what problem does it solve? Why this one and not the alternative? What are its strengths and weaknesses? What typically goes wrong? And before I take over operations, I want to have seen the platform under pressure once, with a runbook and a failure test.

## What I take away from this

Designing the framework is more demanding than rubber-stamping every step. My guidelines have to become more precise, because an agent builds exactly what is written there. In return, it is no longer my free time that sets the pace, and projects that would once have been too large are now doable. I am curious where this takes fruehlux.
