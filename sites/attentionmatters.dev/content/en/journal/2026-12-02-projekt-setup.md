---
title: "A house rulebook for AI sessions"
description: "How fruehlux records working rules for AI sessions in CLAUDE.md, CONTRIBUTING.md and a single check script, as part of a small software factory."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
sourceHash: "1610d57cfce9f097"
machineTranslated: true
---

## Context

What only exists in the chat has to be learned again by every new session. It is like living in a block of flats where the rules are passed on only by word of mouth: every new tenant learns them differently, or not at all, until someone puts a house rulebook in the stairwell. In fruehlux I work so that Claude does the implementation and I decide and check, but much of the agreement around that had only been in the chat until now. In my second project klarflux, this way of working was already fairly mature, and Story 2 was meant to adopt it deliberately: what has proven itself in two projects becomes a shared building block of my small software factory.

## Approach

We wrote the rules down where every session can find them. `CLAUDE.md` contains the hard rules, such as no secrets and no manual changes to the infrastructure, as well as the way of working: explain first, then build, one question at a time. `CONTRIBUTING.md` describes how an idea becomes a change, with a definition of ready and a definition of done. A story is only finished when its infrastructure can be set up and torn down from code, and when I can explain it.

ADR-0012 keeps a list of the building blocks that fruehlux shares with other projects, including their origin and deviations, and every pull request says whether it touches one of them. All checks have a single entry point with `tools/check.sh`, so the same thing runs locally, in the pre-commit hook and in CI. Tools run in fixed versions, and updates come in weekly via Dependabot.

## Result

A new session now starts with the same rules as the last one, and CI checks what can be checked. One gap showed up straight away, though: in my cloud sessions from my smartphone, the pre-commit hooks do not run at all. So CI is the binding authority, and I will look at how checks can also kick in reliably there at an early stage after the MVP.

One part of the picture falls short: hardly any tenant reads a house rulebook. Claude does read the `CLAUDE.md` at the start of every session, though, and CI also checks whatever can be checked.

**What I take away from this:** when working with AI agents, rules belong in the repository as docs-as-code, and a control only works once it is automated. A single check script for local use and CI stops them drifting apart, and a list of shared building blocks keeps several projects on the same track.
