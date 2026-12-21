---
title: "Who tidies up after the agents?"
description: "How an architecture agent with read-only access finds leftovers, contradictions and gaps in the repositories every two weeks, and why a human still decides in the end."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
sourceHash: "3e29cfe6d7fe1de1"
machineTranslated: true
---

## Context

When agents build quickly, things are left behind quickly too. In my projects, Claude writes the code, often spontaneously in between, and the CI checks every change. What it does not check are things that there is no rule for: an experiment whose code is still in the repository after the decision, a README that describes a button that no longer exists, or a decision that has been accepted and is still marked as a proposal. Taken separately, this is harmless; together, it makes a repository unreliable.

## Approach

In a company, internal audit would take care of something like this. It does not build anything, it only has read rights, checks regularly on its own, and presents a report to management, which then decides. That is exactly how we designed the architecture agent, deliberately stricter than a private project would require.

It checks the repositories with code every two weeks and on demand, and only the main branch. Anything that belongs to an open issue or pull request counts as work in progress and is not a finding. Five areas are part of its remit: leftovers, the separation of application and platform, contradictory documentation, missing tests, and deviations from the shared building blocks of the projects.

The language model is not allowed to change anything. It writes its report to a file, and only then does a separate step in the workflow create an issue from it. There, I decide on each finding with a tick box, and only what I approve becomes a normal issue in the relevant project. Beforehand, we set measurable goals: a decision within 14 days, at least 70 per cent real findings, and no more than 15 minutes of work for me per week.

## Result

The first run took just over two minutes and produced five findings, including leftovers from a finished experiment and decisions whose status had not been updated. I checked three of them at random; all three were correct. Whether the hit rate holds up will be shown by the pilot over three reports; after that, we will tighten the remit.

In one respect, the analogy with internal audit falls short: it is independent of the people it checks. Here, a language model is checking the work of another run of the same model, and that is exactly why the decision remains with me.

**What I take away from this:** A quality agent is an automated control and belongs at the end of a chain: first a rule, then a deterministic check, and only for what needs a judgement, an agent. With read-only access, a report instead of its own changes, and measurable goals, it remains a human-in-the-loop system that takes work off my hands without taking over decisions.
