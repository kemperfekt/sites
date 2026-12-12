---
title: "Even the watchdog needs a watchdog"
description: "How fruehlux’s CI checks every change with Checkov and Trivy, and why the security tools themselves are protected by checksum verification (supply chain security)."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
sourceHash: "32c2d643035b9a1c"
machineTranslated: true
---

## Context

A security scanner sees everything, and that is exactly what makes it dangerous. Story 3 of fruehlux was the first one I led as architect: I set the goal and the framework, the agents built, and the CI checked. The aim was that no change should reach `main` without passing through a security gate.

## Approach

We added four checks to the CI. Terraform checks formatting and validity, Checkov checks the infrastructure code against security rules, and Trivy scans the repository for secrets and known vulnerabilities. In addition, a lock in the Terraform state prevents two runs from changing the infrastructure at the same time. The same script runs locally and in GitHub, and if a tool is missing in CI, it aborts instead of quietly skipping the check.

Checkov also reports best practices that do not fit a small platform. I deliberately accepted six of 27 checks, for example the replication of the state bucket to a second region, which would double the costs, while versioning already protects against loss. Every exception is in the code with a justification, and I track their number in the weekly report.

The most important decision concerned the tools themselves. In March 2026, the official GitHub Action for Trivy was compromised and stole credentials from CI runs. A compromised scanner is a master key, so we run all security tools in fixed versions, and their checksum is compared before they start. If it does not match, the tool does not run.

## Result

We tested the protection: an intentionally added AWS key was blocked before it could reach `main`. Two situations have stayed with me. If the CI is red in the morning even though nobody changed anything, a vulnerability in a dependency became known overnight, and that is intended. If Terraform says “state locked”, I first check whether no other run is actually active, and only then do I unlock it.

**What I take away from this:** Supply chain security also applies to the security tools in the CI: fixed versions, checksums, and aborting instead of silently skipping. Exceptions to policy-as-code rules (Checkov) belong with a justification next to the resource and in a metric, so that an exception does not become a habit.
