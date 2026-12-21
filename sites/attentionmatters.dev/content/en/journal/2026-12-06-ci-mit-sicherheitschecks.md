---
title: "Even the watchdog needs a watchdog"
description: "How fruehlux CI checks every change with Checkov and Trivy, and why the checking tools themselves are protected by checksum (supply chain security)."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
sourceHash: "ee8c0a93a0f4827e"
machineTranslated: true
---

## Context

A security scanner sees everything, and that is exactly what makes it dangerous. Story 3 of fruehlux was the first I led as architect: I set the goal and the framework, the agents built, and the CI checked. The aim was that no change could reach `main` without passing through a security gate.

## Approach

We put four checks into the CI. {{< g "terraform" >}}Terraform{{< /g >}} checks formatting and validity, Checkov checks the infrastructure code against security rules, and Trivy scans the repository for secrets and known vulnerabilities. On top of that, a lock in the Terraform state prevents two runs from changing the infrastructure at the same time. The same script runs locally and in GitHub, and if a tool is missing in the CI, it stops rather than silently skipping the check.

Checkov also reports best practices that do not suit a small platform. I deliberately accepted six of 27 checks, such as replicating the state bucket to a second region, because versioning already protects against data loss and a second region would bring more overhead than benefit for a small platform. Every exception is documented in the code with a reason, and I track the number in the weekly report.

The most important decision concerned the tools themselves. In March 2026, the official Trivy GitHub Action was hijacked and stole credentials from CI runs. A compromised scanner is a master key, which is why all our checking tools run in fixed versions, and their checksums are compared before they start. If they do not match, the tool does not run.

## Outcome

We tested the protection: an intentionally added AWS key was blocked before it could reach `main`. Two situations have stayed with me. If the CI is red in the morning even though nobody changed anything, a vulnerability in a dependency was announced overnight, and that is intentional. If Terraform says “state locked”, I first check whether no other run is active, and only then unlock it.

In one respect, the watchdog image falls short: you check a real dog by watching it. You check a checking tool before it even starts, through its version and its checksum.

**What I take from this:** Supply chain security also applies to the security tools in CI: fixed versions, checksums, and stopping instead of silently skipping. Exceptions to policy-as-code rules (Checkov) belong next to the resource with a reason, and in a metric, so that an exception does not become a habit.
