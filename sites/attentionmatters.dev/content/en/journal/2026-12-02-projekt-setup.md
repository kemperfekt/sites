---
title: "Rules belong in the repository, not in the chat"
description: "How fruehlux stores working rules for AI sessions in CLAUDE.md, CONTRIBUTING.md and a single check script as part of a small software factory."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
sourceHash: "05c34c12e2ef045e"
machineTranslated: true
---

## Context

What only lives in the chat has to be learnt again by every new session. In fruehlux I work in a way where Claude implements and I decide and check, but many of the agreements for that were only ever in the chat. In my second project klarflux, this way of working was already quite mature, and Story 2 was meant to take it over deliberately: what has proven itself in two projects becomes a shared building block of my small software factory.

## Approach

We wrote the rules where every session can find them. The `CLAUDE.md` contains the hard rules, such as no secrets and no manual changes to the infrastructure, as well as the way of working: explain first, then build, one question at a time. The `CONTRIBUTING.md` describes how an idea becomes a change, with Definition of Ready and Definition of Done. A story is only finished when its infrastructure can be created and removed from code and I can explain it.

ADR-0012 keeps a list of the building blocks that fruehlux shares with other projects, with their origin and differences, and every pull request says whether it touches one of them. All checks have a single entry point with `tools/check.sh`, so the same thing runs locally, in the pre-commit hook and in CI. Tools run in fixed versions, and updates come weekly via Dependabot.

## Result

A new session now starts with the same rules as the last one, and CI checks what can be checked. One gap showed up immediately, though: in my cloud sessions from my smartphone, the pre-commit hooks do not run at all. So CI is the binding one, and I will look at how checks can also trigger reliably and early there after the MVP.

**What I take from this:** When working with AI agents, rules belong in the repository as docs as code, and a check only matters once it is automated. A single check script for local use and CI keeps the two from drifting apart, and a list of shared building blocks keeps several projects aligned.
