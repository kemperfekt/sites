---
title: "The watchdog needs a watchdog too"
description: "How the fruehlux CI checks every change with Checkov and Trivy, and why the tools themselves are protected with checksums (supply chain security)."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
sourceHash: "c5a9ea03894fb156"
machineTranslated: true
---

## Context

A security scanner sees everything, and that is exactly what makes it dangerous. Story 3 at fruehlux was the first one I led as architect: I set the goal and the frame, the agents built it, and the CI checked it. The aim was for no change to reach `main` without passing through a security gate.

## Approach

We put four checks into the CI. Terraform checks formatting and validity, Checkov checks the infrastructure code against security rules, and Trivy scans the repository for secrets and known vulnerabilities. On top of that, a lock in the Terraform state prevents two runs from changing the infrastructure at the same time. The same script runs locally and in GitHub, and if a tool is missing in CI, it stops instead of silently skipping the check.

Checkov also reports best practices that do not fit a small platform. I deliberately accepted six out of 27 checks, for example replication of the state bucket to a second region, because versioning already protects against loss and a second region would create more operational effort than benefit for a small platform. Every exception is recorded in the code with a reason, and I track their number in the weekly report.

The most important decision concerned the tools themselves. In March 2026, the official GitHub Action for Trivy was hijacked and stole credentials from CI runs. A compromised scanner is a master key, so all our security tools run in fixed versions, and their checksums are compared before they start. If they differ, the tool does not run.

## Result

We tested the protection: an intentionally inserted AWS key was blocked before it could reach `main`. Two situations have stayed with me. If the CI is red in the morning even though nobody changed anything, a vulnerability in a dependency was announced overnight, and that is exactly as it should be. If Terraform says "state locked", I first check whether no other run is actually active, and only then do I unlock it.

At one point, the watchdog image falls short: you check a real dog by watching it. You check a security tool before it even starts, through its version and its checksum.

**What I take away from this:** supply chain security also applies to the security tools in CI: fixed versions, checksums, and stopping instead of silently skipping. Exceptions to policy-as-code rules (Checkov) belong next to the resource with a reason and in a metric, so that an exception does not become a habit.
