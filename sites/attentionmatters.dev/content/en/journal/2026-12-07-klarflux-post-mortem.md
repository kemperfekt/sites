---
title: "A small feature, a whole workday"
date: 2026-12-07
draft: false
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring"]
sourceHash: "72fe20519d39e03e"
machineTranslated: true
---

In fact, klarflux was only meant to learn a small check today: compare the must-have criteria of an advert with my no-gos, for example lots of travel. By the end of the day, it had turned into 13 pull requests in about four hours, I’d lost track, and one deviation from the acceptance criterion had been merged without me having decided on it. Nothing was broken, but the day deserved a
[Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md).

## What was behind it

Every AI step in klarflux had been created in its own agent session, each as a copy of the previous one. That meant reading the texts, forming the batches and evaluating the responses existed up to four times over, and two modules had more than 600 lines. A fifth step therefore had to touch something everywhere. A code review four days earlier had already spotted exactly that, but nobody had taken it into account during planning.

I had assumed that regular clean-up was agreed, but it wasn’t. Agents have no sense of time, but they can measure how large the code is that a change touches. We had just never asked them to.

## What changed

Each story now gets a size from S to XL in advance, measured by the code it touches. A deviation from the acceptance criterion is a question to me before the pull request is created. And there is always only one session running at a time, starting with nothing but an issue number, so I no longer have to copy prompts back and forth between chats.

## What I take from this

For me, this is an important learning for instructions to agents: they only clean up the code regularly if you tell them to. What an experienced development team does as a matter of course does not just happen if it is not in the rules from the start. And where I can, I also make it visible: CI now reports modules with more than 300 lines, so I notice it when a rule slips through the net.
