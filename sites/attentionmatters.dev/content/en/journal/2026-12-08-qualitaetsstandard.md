---
title: "A quality standard for all projects"
description: "How ADR-0016 brought quality goals, supply chain security and limits against code erosion into all repositories as a shared baseline."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
sourceHash: "e036497e1980ce90"
machineTranslated: true
---

## Context

An agent cannot hit a target that is not written down anywhere. In fruehlux, WuffChat and klarflux, I set the goal and the framework, Claude writes the code, and CI is the binding check. But that only works as far as the framework goes. In building work, there is the building code: it does not prescribe what a house looks like, but what it must carry and how that must be checked. A review of the three repositories at the start of December showed a fairly mature process with four gaps: quality goals such as performance were not written down anywhere, dependencies were not checked for vulnerabilities everywhere, third-party GitHub Actions were tied to version labels that could be redirected, warning signs for growing code were only instructions rather than checks, and rules for small, low-cost agent sessions only applied in klarflux.

## Approach

In ADR-0016 we compared three paths: each project closes its own gaps, a template repository as a software factory, or a shared baseline in fruehlux. A template would have been cleaner, but the conventions are still changing too often, so we went with the shared baseline.

Each project writes three to five prioritised quality goals, each with a scenario, metric, threshold and check point. A goal without an automatic check is explicitly treated as a gap. The goals are deliberately different: for the platform, security, reproducibility and cost; for WuffChat, response quality and robustness; for klarflux, that nothing relevant gets lost. For the supply chain, Trivy checks the dependencies, third-party actions are pinned to the commit hash, and Dependabot keeps them up to date. CI reports files over 300 lines, sessions stay small with a handover in the issue, and evaluations only run as a smoke set when prompts change.

The supply chain immediately became its own story in every project, because it was a security risk. Everything else follows once a story is touching the affected files anyway.

## Result

WuffChat adopted the baseline on the same day, klarflux the next, and halokline had it from the start. I now measure results against written goals rather than my impression, and the agents get their feedback from checks rather than from a code review. The price is in the ADR: more documents to maintain, harder-to-read pipelines, and more update pull requests, which we bundle weekly.

There is one point where the building-code comparison falls short: there, an authority checks, and usually only once. With us, CI checks on every change, and a goal without an automatic check counts as a gap.

**What I take from this:** quality goals as quality attribute scenarios with a metric and threshold make quality testable for AI agents. Pinning to commit hashes and dependency scanning are mandatory as soon as agents can merge themselves when CI is green.
