---
title: "A quality standard for all projects"
description: "How ADR-0016 brought quality goals, supply chain security and guardrails against code erosion into every repository as a shared baseline."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
sourceHash: "df559c821f0221c6"
machineTranslated: true
---

## Context

An agent cannot hit a target that is nowhere to be found. In fruehlux, WuffChat and klarflux, I set the goal and the frame, Claude writes the code, and the CI is the binding check. But that only holds as far as the frame does. In construction, there is the building code for that: it does not say what a house should look like, but what it must carry and how that is checked. A review of the three repositories at the start of December showed a fairly mature process with four gaps: quality goals such as performance were nowhere to be found, dependencies were not checked for vulnerabilities everywhere, and third-party GitHub Actions relied on mutable version tags, warning signs for code sprawl were only instructions rather than checks, and rules for small, low-cost agent sessions applied only in klarflux.

## Approach

In ADR-0016, we compared three paths: each project closes its own gaps, a template repository as a software factory, or a shared baseline in fruehlux. A template would have been cleaner, but the conventions are still changing too much for that, so it became the shared baseline.

Each project writes three to five prioritised quality goals, each with a scenario, metric, threshold and check point. A goal without an automatic check is explicitly considered a gap. The goals are deliberately different: on the platform, security, reproducibility and cost; in WuffChat, response quality and robustness; in klarflux, that nothing relevant gets lost. For the supply chain, Trivy checks the dependencies, third-party actions are pinned to the commit hash, and Dependabot keeps them up to date. The CI reports files over 300 lines, sessions stay small with a handover in the issue, and evaluations only run as a smoke set when prompts change.

The supply chain became its own story in every project straight away, because it was a security risk. Everything else comes along as soon as a story touches the files concerned anyway.

## Result

WuffChat adopted the baseline on the same day, klarflux the next, and halokline had it from the start. I now measure results against written goals rather than my impression, and the agents get their feedback from checks rather than from a code review. The price is stated in the {{< g "adr" >}}ADR{{< /g >}}: more documents to maintain, harder-to-read pipelines, and more update pull requests, which we bundle weekly.

In one respect, the building-code comparison falls short: there, an office checks, and usually only once. With us, the CI checks on every change, and a goal without an automatic check counts as a gap.

**What I take from this:** quality goals as quality attribute scenarios with a metric and threshold make quality verifiable for AI agents. Pinning to commit hashes and dependency scanning are mandatory as soon as agents are allowed to merge on green CI.
