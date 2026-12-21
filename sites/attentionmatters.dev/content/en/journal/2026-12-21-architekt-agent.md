---
title: "Who tidies up after the agents?"
description: "How an architect agent with read-only access finds leftovers, contradictions and gaps in the repositories every two weeks, and why a person decides in the end."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
sourceHash: "e217ac0d24bd5ddb"
machineTranslated: true
---

## Context

When agents build quickly, things get left behind just as quickly. In my projects, Claude writes the code, often spontaneously in between, and CI checks every change. What it does not check are things for which there is no rule: an experiment whose code is still in the repository after the decision, a README that describes a button that no longer exists, or a decision that has been made but is still marked as a suggestion. Individually, that is harmless; together, it makes a repository unreliable.

## Approach

In a company, internal audit takes care of this kind of thing. It does not build anything, it only has read access, checks regularly on its own, and presents a report to the management, which then decides. That is exactly how we designed the architect agent, deliberately stricter than a private project would require.

It checks the repositories with code every two weeks and on demand, and only the main branch. Anything that belongs to an open issue or pull request counts as work in progress and is not a finding. Its remit covers five areas: leftovers, the separation of application and platform, contradictory documentation, missing tests, and deviations from the shared building blocks of the projects.

The language model is not allowed to change anything. It writes its report to a file, and only a separate step in the workflow creates an issue from it. There, I decide on each finding with a tick, and only what I approve becomes a normal issue in the project concerned. Beforehand, we set measurable goals: a decision within 14 days, at least 70 per cent genuine findings, and no more than 15 minutes of my time per week.

## Result

The first run took just over two minutes and brought back five findings, including leftovers from a completed experiment and decisions whose status had not been updated. I reviewed all five, and all five were justified. For one of them, however, the agent had named the wrong repository, so we tightened its remit at that point. Because the findings were so clear, it should be able to suggest such corrections itself as a pull request in future, but I will still merge them. Whether the hit rate holds up will be shown by the pilot over three reports.

In one respect, the picture of internal audit falls short: it is independent of the people it audits. Here, a language model checks the work of another run of the same model, and that is exactly why the decision remains with me.

**What I take away from this:** A quality agent is an automated check and belongs at the end of a chain: first a rule, then a deterministic check, and only for what needs a judgement, an agent. With read-only access, suggestions instead of its own changes, and measurable goals, it remains a human-in-the-loop system that takes work off our hands without taking over decisions.
