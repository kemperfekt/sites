---
title: "Two pairs of eyes see more than one"
description: "How a Claude skill with separate roles for creation and fit review is meant to reduce the rework needed for application materials."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung", "review"]
sourceHash: "354aea0767e43a37"
machineTranslated: true
---

## Context

More rules do not make a text better if the same perspective writes and checks it. klarflux helps me write cover letters and CVs, with a skill that I call up in a Claude session, and every statement has to be based on an entry in my experience inventory. Even so, I still spent one to two hours reworking each draft. Two causes became clear: the cover letter often started with a story that was more than ten years old, and the fit for the role was only checked right at the end, when the drafts were already complete in front of me.

## Approach

We therefore split the skill into two separate roles, each with its own description ([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0031-writer-agent-and-recruiter-review.md)). Before that, the session gathers everything and writes a short briefing with three or four core requirements, in other words what the role really needs, rather than the whole list from the job ad.

The first role creates the documents using only this briefing. The second checks them for fit, roughly as someone would who looks through lots of applications: what does this feel like in the first few seconds, is every core requirement backed up, and are the most recent roles first? Both roles start with fresh context, so the review does not already know what the creation had in mind. Improvements go back to creation at most twice, and if a fact is missing, the session asks me one question at a time.

## Result

I only see the drafts once both roles are finished, and then I read them through carefully myself before anything goes out. Strictly speaking, that makes three pairs of eyes with mine included. Whether the rework really goes down because of this is still a hypothesis, so I measure it after every application.

The same model carries out both roles, so the independence of the review only goes as far as the context is kept separate.

**What I take away from this:** A generator-critic pattern with separate context for creation and review finds more than a single prompt with ever more rules. A short briefing with a few core requirements is the real lever here, because both roles work to the same standard. The human remains the final check (Human in the Loop).
