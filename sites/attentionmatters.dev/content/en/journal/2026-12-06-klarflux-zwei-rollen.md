---
title: "Two pairs of eyes see more than one"
description: "How a Claude skill with separate roles for drafting and fit review is meant to reduce the amount of reworking needed for application materials."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung", "review"]
sourceHash: "b22a10d945341a35"
machineTranslated: true
---

## Context

More rules do not make a text better if the same pair of eyes writes and checks it. klarflux helps me write cover letters and CVs, with a skill I call up in a Claude session, and every statement has to be based on an entry in my experience inventory. Even so, I was still spending one to two hours reworking every draft. Two causes became clear: the cover letter often began with a story from more than ten years ago, and the fit for the role was only checked right at the end, when the drafts were already sitting in front of me finished.

## Approach

We therefore split the skill into two separate roles, each with its own description ([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md)). Before that, the session gathers everything together and writes a short briefing with three or four key requirements, meaning what the role really needs rather than the whole list from the advert.

The first role creates the documents using only this briefing. The second checks them for fit, roughly the way someone does who looks through many applications: How does this feel in the first few seconds, is every key requirement backed up, and are the most recent roles at the front? Both roles start with fresh context, so the review does not already know what the drafting had in mind. Improvements go back to drafting at most twice, and if a fact is missing, the session asks me, one question at a time.

## Result

I only see the drafts once both roles are finished, and then I read them through carefully myself before anything goes out. Strictly speaking, that makes three pairs of eyes with mine included. Whether this really reduces the amount of reworking is still only a hypothesis, so I measure it after every application.

There is one place where the image does not quite fit: two pairs of eyes usually means two people. Here it is the same model in two roles, so the review is only as independent as the context is separated.

**What I take from this:** A generator-critic pattern with separate context for drafting and review finds more than a single prompt with ever more rules. A short briefing with a few key requirements is the real lever here, because both roles work to the same standard. The human remains the final check (Human in the Loop).
