---
title: "A house rule for AI sessions"
description: "How fruehlux keeps working rules for AI sessions in CLAUDE.md, CONTRIBUTING.md and a single check script, as part of a small software factory."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
sourceHash: "b87691f593309b23"
machineTranslated: true
---

## Context

What only lives in chat has to be learnt again by every new session. It is like a block of flats where the rules are only passed on verbally: every new tenant hears them differently, or not at all, until someone puts up a house rule notice in the stairwell. In fruehlux I work in a way where Claude does the implementation and I decide and check, but many of the agreements for that have so far only existed in chat. In my second project klarflux, this way of working was already fairly mature, and Story 2 was meant to adopt it deliberately: what has proven itself in two projects becomes a shared building block of my small software factory.

## Approach

We wrote the rules where every session can find them. `CLAUDE.md` contains the hard rules, such as no secrets and no manual changes to the infrastructure, as well as the way of working: explain first, then build, one question at a time. `CONTRIBUTING.md` describes how an idea becomes a change, with a Definition of Ready and a Definition of Done. A story is only finished once its infrastructure can be created from code and torn down again, and I can explain it.

ADR-0012 keeps a list of the building blocks that fruehlux shares with other projects, with their origins and differences, and every pull request says whether it touches one of them. All checks have a single entry point with `tools/check.sh`, so the same thing runs locally, in the pre-commit hook and in CI. Tools run in fixed versions, and updates come in weekly via Dependabot.

## Result

A new session now starts with the same rules as the last one, and CI checks what can be checked. One gap became obvious straight away, though: in my cloud sessions from my smartphone, the pre-commit hooks do not run at all. So CI is the binding source, and I will look at how checks can also reliably catch things early there after the MVP.

**What I take from this:** When working with AI agents, rules belong in the repository as docs-as-code, and a check only has an effect once it is automated. A single check script for local use and CI prevents the two from drifting apart, and a list of shared building blocks keeps several projects on the same line.
