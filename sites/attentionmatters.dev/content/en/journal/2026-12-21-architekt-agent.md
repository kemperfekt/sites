---
title: "Who tidies up after the agents?"
description: "How an architect agent with read-only access finds leftovers, contradictions and gaps in the repositories every two weeks, and why a human makes the final decision."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
sourceHash: "f4d4ac70d74be596"
machineTranslated: true
---

## Context

When agents build quickly, things get left behind just as quickly. In my projects, Claude writes the code, often on the fly in between, and CI checks every change. What it does not check are the things there is no rule for: an experiment whose code is still in the repository after the decision, a README that describes a button that no longer exists, or a decision that has been made but is still marked as a proposal. Taken on their own, these are harmless; together, they make a repository unreliable.

## Approach

In a company, this kind of thing is handled by internal audit. It does not build anything, it has read-only access, checks regularly on its own initiative, and submits a report to management, which then makes the decision. That is exactly how we set up the architect agent, deliberately more strictly than a private project would require.

It checks the repositories with code every two weeks and on demand, and only the main branch. Anything that belongs to an open issue or pull request counts as work in progress and is not a finding. Its remit covers five areas: leftovers, the separation of application and platform, contradictory documentation, missing tests, and deviations from the shared building blocks of the projects.

The language model is not allowed to change anything. It writes its report to a file, and only a separate step in the workflow creates an issue from that. There I decide on each finding with a tick box, and only what I approve becomes a normal issue in the project concerned. Beforehand, we set measurable goals: a decision within 14 days, at least 70 per cent genuine findings, and at most 15 minutes of my time per week.

## Result

The first run took just over two minutes and produced five findings, including leftovers from a finished experiment and decisions whose status had not been updated. I reviewed all five, and all five were justified. For one, we first thought it had named the wrong repository. On a second look, the finding was correct, and it even applied to a second repository. It was the follow-up check that was wrong, not the agent. Because the findings were so clear, it should in future be allowed to suggest such corrections itself as a pull request; I will still be the one to merge them. Whether the hit rate holds up will be shown by the pilot over three reports.

Because a language model here is checking the work of another run of the same model, the decision remains with me.

**What I take away from this:** A quality agent is an automated check and belongs at the end of a chain: first a rule, then a deterministic check, and only for what needs a judgement, an agent. With read-only access, suggestions instead of its own changes, and measurable goals, it remains a human-in-the-loop system that takes work off our hands without taking over decisions.
