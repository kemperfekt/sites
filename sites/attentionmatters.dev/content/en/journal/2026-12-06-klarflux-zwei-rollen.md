---
title: "Two pairs of eyes see more than one"
description: "How a Claude skill with separate roles for creation and fit checking is meant to reduce rework on application documents."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung", "review"]
sourceHash: "988a44c3b7d4947b"
machineTranslated: true
---

## Context

More rules do not make a text better if the same pair of eyes writes and checks it. klarflux helps me write cover letters and CVs, with a skill I call up in a Claude session, and every statement has to be backed by an entry in my experience inventory. Even so, I still spent one to two hours reworking each draft. Two causes emerged: the cover letter often began with an anecdote instead of the task the role is really about, and the fit to the job was only checked right at the end, when the drafts were already finished in front of me.

## Approach

We therefore split the skill into two separate roles, each with its own description ([ADR-0031](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0031-writer-agent-and-recruiter-review.md)). First, the session gathers everything and writes a short briefing with three or four key requirements, in other words, what the role really needs, rather than the whole list from the job ad.

The first role creates the documents from this briefing only. The second checks them for fit, roughly as someone would who reviews lots of applications: What impression does this make in the first few seconds, is every key requirement backed by evidence, and are the most recent roles shown first? Both roles start with fresh context so that the review does not already know what the writer was thinking. Improvements go back to the writer at most twice, and if a fact is missing, the session asks me one question at a time.

## Result

I only see the drafts once both roles are finished, and then I read them carefully myself before anything is sent out. Strictly speaking, that makes three pairs of eyes including mine. Whether this really reduces rework is still a hypothesis, so I measure it after every application.

Both roles are handled by the same model, so the review is only independent to the extent that the context is kept separate.

**What I take from this:** A generator-critic pattern separates the context of creation and review, so the check reads without bias. A short briefing with a few key requirements gives both roles the same standard. The human remains the final check (Human in the Loop).
