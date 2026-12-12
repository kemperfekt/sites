---
title: "Two pairs of eyes see more than one"
description: "How a Claude Skill with separate roles for creation and suitability checking is meant to reduce the follow-up work on application documents."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung", "review"]
sourceHash: "ddf8b44b32d67f6b"
machineTranslated: true
---

## Context

More rules do not make a text better if the same pair of eyes writes and checks it. klarflux helps me write cover letters and CVs, with a Skill I call up in a Claude session, and every statement has to be backed by an entry in my experience inventory. Even so, I was still spending one to two hours revising each draft. Two causes became clear: the cover letter often started with a story from more than ten years ago, and the fit for the role was only checked at the very end, when the drafts were already finished in front of me.

## Approach

We therefore split the Skill into two separate roles, each with its own description ([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md)). Beforehand, the session gathers everything and writes a short briefing with three or four core requirements, in other words what the role really needs, rather than the whole list from the advert.

The first role creates the documents only from this briefing. The second checks them for suitability, roughly as someone does who looks through many applications: how does it come across in the first few seconds, is every core requirement supported, and are the most recent roles at the front? Both roles start with fresh context, so the review does not already know what the creation was thinking. Improvements go back to the creation at most twice, and if a fact is missing, the session asks me one question at a time.

## Result

I only get to see the drafts once both roles are finished, and then I read them through carefully myself before anything goes out. Strictly speaking, with me included, that makes three pairs of eyes. Whether the follow-up work really goes down is still only a hypothesis, so I measure it after every application.

**What I take from this:** A generator-critic pattern with separate context for creation and review finds more than a single prompt with ever more rules. A short briefing with a few core requirements is the real lever, because both roles work to the same standard. The human remains the final check (Human in the Loop).
