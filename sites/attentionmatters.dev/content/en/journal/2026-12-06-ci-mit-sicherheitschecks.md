---
title: "Even the watchdog needs a watchdog"
description: "How the fruehlux CI checks every change with Checkov and Trivy, and why the security tools themselves must be protected (Supply Chain Security)."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
sourceHash: "dd00920a51e48568"
machineTranslated: true
---

## Context

A security scanner sees everything, and that is exactly what makes it dangerous. Story 3 from fruehlux was the first one I led as an architect: I set the goal and the framework, the agents built it, and the CI checked it. The aim was for no change to reach `main` without passing through a security gate.

## Approach

We put three checking tools into the CI. {{< g "terraform" >}}Terraform{{< /g >}} checks format and validity, Checkov checks the infrastructure code against security rules, and Trivy scans the repository for secrets and known vulnerabilities. On top of that, a lock in the Terraform state prevents two runs from changing the infrastructure at the same time. The same script runs locally and in GitHub, and if a tool is missing in the CI, it stops rather than silently skipping the check.

Checkov also reports best practices that do not suit a small platform. I deliberately accepted six of 27 checks, for example the replication of the state bucket to a second region, because versioning already protects against loss and a second region would create more operational work than benefit for a small platform. Every exception is documented with a reason in the code, and I track their number in the weekly report.

The most important decision concerned the tools themselves. In March 2026, the official GitHub Action for Trivy was compromised and stole credentials from CI runs. A compromised scanner is a master key, so all our security tools run in fixed versions, and for Terraform and Trivy the checksum is verified before installation. If it does not match, the installation stops.

## Result

We tested the protection: when I deliberately added an AWS key, Trivy flagged it, and with a finding like that no change reaches `main`. Two situations have stayed with me. If the CI is red in the morning on a pull request, even though the change itself is not the cause, a vulnerability in a dependency became known overnight, and that is exactly what we want. If Terraform reports "state locked", I first check whether another run is actually active, and only then unlock it.

**What I take away:** Supply Chain Security also applies to the security tools in the CI: fixed versions, checksums, and stopping instead of silently skipping. Exceptions to policy-as-code rules (Checkov) belong next to the resource with a reason and in a metric, so that an exception does not become a habit.
