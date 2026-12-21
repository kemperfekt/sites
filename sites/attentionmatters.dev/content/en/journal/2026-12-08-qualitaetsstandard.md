---
title: "A quality standard for all projects"
description: "How ADR-0016 brought quality goals, supply chain security and limits against code erosion into all repositories as a shared foundation."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
sourceHash: "84aa76b7412da9d7"
machineTranslated: true
---

## Context

An agent cannot hit a target that is not written down anywhere. In fruehlux, WuffChat and klarflux, I set the goal and the framework, Claude writes the code, and CI is the binding check. But that only holds as far as the framework does. In construction, there is the building regulations for that: they do not prescribe what a house looks like, but what it has to carry and how that is checked. A review of the three repositories at the start of December showed a fairly mature process with four gaps: quality goals such as performance were written down nowhere, dependencies were not checked for vulnerabilities everywhere, and third-party GitHub Actions depended on mutable version labels, warning signs for code sprawl were only instructions rather than checks, and rules for small, inexpensive agent sessions only applied in klarflux.

## Approach

In ADR-0016, we compared three options: each project closes its own gaps, a template repository as a software factory, or a shared foundation in fruehlux. A template would have been cleaner, but the conventions still change too often for that, so the shared foundation won.

Each project writes three to five prioritised quality goals, each with a scenario, metric, threshold and check point. A goal without an automatic check is explicitly treated as a gap. The goals are deliberately different: on the platform, security, reproducibility and cost; in WuffChat, response quality and robustness; in klarflux, that nothing relevant gets lost. For the supply chain, Trivy checks the dependencies, third-party actions are pinned to the commit hash, and Dependabot keeps them up to date. CI reports files over 300 lines, sessions stay small with a handover in the issue, and evaluations only run as a smoke set for prompt changes.

The supply chain immediately became its own story in each project, because it was a security risk. Everything else comes with it as soon as a story touches the affected files anyway.

## Result

WuffChat adopted the foundation on the same day, klarflux the next, and halokline had it from the start. I now measure results against written goals rather than my impression, and the agents get their feedback from checks rather than from a code review. The cost is in the {{< g "adr" >}}ADR{{< /g >}}: more documents to maintain, more hard-to-read pipelines, and more update pull requests, which we bundle weekly.

**What I take from this:** quality goals as Quality Attribute Scenarios with a metric and threshold make quality verifiable for AI agents. Pinning to commit hashes and dependency scanning are mandatory as soon as agents can merge themselves with green CI.
