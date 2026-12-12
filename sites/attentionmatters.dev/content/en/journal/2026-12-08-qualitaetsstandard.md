---
title: "A quality standard for all projects"
date: 2026-12-08
draft: false
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
sourceHash: "0c88dfdd8335ca04"
machineTranslated: true
---

All my projects are created in the same way, and so they should also share the same basic level of quality. With ADR-0016, we set down a shared foundation for that, and within two days it had reached all repositories.

## Context

At fruehlux, WuffChat and klarflux, I set the goal and the framework, decide on the architecture and assess the result. Claude writes the code, and CI is the binding check, meaning the automated checks that run on every change. But that only works as far as the framework and these checks reach. A review of the three repositories at the start of December showed that the process was already fairly mature, but had four gaps.

First, quality goals were not written down anywhere. Performance, for example, was not defined in any project, and an agent cannot hit a goal that is not there. Second, the supply chain: klarflux and WuffChat had not checked their dependencies for known vulnerabilities, and third-party GitHub Actions, the building blocks of the pipelines, were only included via a version tag that can be changed afterwards. That is risky when agents can merge on green checks by themselves. Third, there were warning signs for code sprawl, such as modules with more than 300 lines, but only as guidance and not as a check. And fourth, the rules for keeping agent sessions small, and therefore cheap, had only been agreed in klarflux.

## Approach

In the ADR, we compared three paths: each project closes its own gaps, a template repository as a small software factory, or a shared foundation in fruehlux, with each project writing its own quality goals on top. A template would have been cleaner, but the conventions are still changing too often, so it became the shared foundation. It consists of five parts:

- **Quality goals per project:** three to five prioritised goals, each with a scenario, metric, threshold and the place where it is checked. A goal without an automated check is explicitly marked as a gap, and every pull request names the goals it touches. The goals are deliberately different: for the platform, security, reproducibility, cost and operations; for WuffChat, answer quality and robustness against manipulation attempts; for klarflux, that nothing relevant is lost and nothing irrelevant remains.
- **Supply chain:** Trivy checks the dependencies for known vulnerabilities in every CI run, third-party actions are pinned to the commit hash, meaning to exactly one unchangeable version, and Dependabot keeps them up to date.
- **Erosion:** CI reports files over 300 lines, and exceptions are listed with a justification.
- **Small sessions:** one session per phase and issue, a handover in the issue, and a short CLAUDE.md that points to further documents instead of containing everything itself.
- **Evaluations:** when prompts change, only a small smoke set runs; the full test set runs only before sign-off.

The supply chain went in immediately as its own story in every project, because it was a security risk. Everything else will be taken along as soon as a story touches the affected files anyway.

## Outcome

WuffChat adopted the foundation on the same day, klarflux the next day, and halokline has had it from the start, with its own quality goals for a research project. For me, this mainly means that I can measure results against written goals instead of my impression, and that the agents get their feedback from checks rather than from my code review, which is deliberately absent. The cost is set out in the ADR too: several quality documents that need maintaining, pipelines that are harder to read because of the hashes, and more update pull requests, which is why we bundle them weekly.
