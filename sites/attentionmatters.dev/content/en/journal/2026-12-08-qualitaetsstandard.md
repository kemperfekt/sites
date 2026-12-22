---
title: "A quality standard for all projects"
description: "How ADR-0016 brought quality goals, supply chain security and limits against code erosion into all repositories as a shared baseline."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
sourceHash: "b8273e3e98bcdd9f"
machineTranslated: true
---

## Context

An agent cannot hit a target that is not written down anywhere. In fruehlux, WuffChat and klarflux, I set the goal and the framework, Claude writes the code, and the CI is the binding check. But that only works as far as the framework goes. In construction, that is what building regulations are for: they do not prescribe what a house looks like, but what it must bear and how that is checked. A review of the three repositories in early December showed a fairly mature process with four gaps: quality goals such as performance were nowhere documented, dependencies were not checked for vulnerabilities everywhere, and third-party GitHub Actions depended on mutable version tags, warning signs for code sprawl were only instructions rather than checks, and rules for small, cheap agent sessions applied only in klarflux.

## Approach

In ADR-0016, we compared three paths: each project closes its own gaps, a template repository as a software factory, or a shared baseline in fruehlux. A template would have been cleaner, but the conventions still change too often for that, so we chose the shared baseline.

Each project writes three to five prioritised quality goals, each with a scenario, metric, threshold and check point. A goal without an automated check is explicitly treated as a gap. The goals deliberately differ: for the platform, security, reproducibility and cost; for WuffChat, answer quality and robustness; for klarflux, that nothing relevant gets lost. For the supply chain, Trivy checks the dependencies, third-party actions are pinned to the commit hash, and Dependabot keeps them up to date. The CI flags files over 300 lines, sessions should stay small, with a handover in the issue, and evaluations for prompt changes run only as a smoke set.

The supply chain gets its own story in every project straight away, because it is a security risk. Everything else comes along as soon as a story touches the affected files anyway.

## Result

WuffChat adopted most of the baseline on the same day, and klarflux is next. I now measure results against written goals rather than my impression, and the agents get their feedback from checks instead of a code review. The price is in the {{< g "adr" >}}ADR{{< /g >}}: more documents to maintain, less readable pipelines, and more update pull requests, which we bundle weekly.

**What I take from this:** quality goals as quality attribute scenarios with metric and threshold make quality verifiable for AI agents. Pinning to commit hashes and dependency scanning are mandatory as soon as agents are allowed to merge on green CI.
