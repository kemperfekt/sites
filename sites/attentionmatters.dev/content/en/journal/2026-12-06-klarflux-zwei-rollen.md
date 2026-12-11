---
title: "Two pairs of eyes see more than one"
date: 2026-12-06
draft: false
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung"]
sourceHash: "9e25b44303165adc"
machineTranslated: true
---

klarflux also helps me with writing cover letters and CVs, using a skill that I call up in a Claude session. Every statement has to be based on an entry in my experience inventory. Even so, I still spent one to two hours revising each draft, and extra rules in the skill did not change that much.

## What was behind it

For one thing, the skill often began the cover letter with a story from my career that was already more than ten years old. That makes it seem as if the relevant part lies in the past. For another, it only checked right at the end whether the documents really matched the requirements of the role, at a point when I already had the drafts in front of me.

## Two roles in one skill

From today, the skill therefore has two separate roles, each with its own description
([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md)).
The session I speak to first gathers everything and writes a short briefing with three or four core requirements, in other words what the role really needs, rather than the whole list from the advert.

The first role **creates** the documents, and only from this briefing. The second role **checks them for fit**, roughly as someone does who reviews lots of applications: How does this come across in the first few seconds, is every core requirement evidenced, and are the most recent roles at the front? Both roles start with fresh context, so the review does not already know what the creation was thinking.

Anything that can be improved in the wording goes back to the creation stage, at most twice. If a fact is missing, the session asks me one question at a time. Only then do I get to see the drafts, and after that I naturally go over them carefully myself once more before I send anything off.

## What I take from this

Two pairs of eyes see more than one, and strictly speaking mine make three. Whether that really reduces the amount of revision is still a hypothesis for now, and that is why I measure it after every application.
