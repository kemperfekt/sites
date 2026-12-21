---
title: "The watchdog needs a watchdog too"
description: "How the fruehlux CI checks every change with Checkov and Trivy, and why the checking tools themselves are protected by checksum (supply chain security)."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
sourceHash: "5f6ea4a29af39405"
machineTranslated: true
---

## Context

A security scanner sees everything, and that is exactly what makes it dangerous. Story 3 of fruehlux was the first one I led as architect: I set the goal and the framework, the agents built it, and the CI checked it. The aim was that no change could reach `main` without passing through a security gate.

## Approach

We put four checks into the CI. {{< g "terraform" >}}Terraform{{< /g >}} checks formatting and validity, Checkov checks the infrastructure code against security rules, and Trivy scans the repository for secrets and known vulnerabilities. On top of that, a lock in the Terraform state prevents two runs from changing the infrastructure at the same time. The same script runs locally and in GitHub, and if a tool is missing in the CI, it fails instead of silently skipping the check.

Checkov also reports best practices that do not fit a small platform. I deliberately accepted six of 27 checks, for example replicating the state bucket to a second region, because versioning already protects against loss and a second region would bring more operations than benefit for a small platform. Every exception is recorded in the code with a justification, and I track the number in the weekly report.

The most important decision concerned the tools themselves. In March 2026, the official GitHub Action for Trivy was hijacked and stole credentials from CI runs. A compromised scanner is a master key, so all our checking tools run in a fixed version, and their checksum is compared before they start. If it does not match, the tool does not run.

## Result

We tested the protection: an intentionally inserted AWS key was blocked before it could reach `main`. Two situations have stayed with me. If the CI is red in the morning even though nobody changed anything, a vulnerability in a dependency was disclosed overnight, and that is intended. If Terraform reports “state locked”, I first check whether there really is no other run active, and only then unlock it.

**What I take away from this:** supply chain security also applies to the security tools in the CI: fixed versions, checksums, and aborting instead of silently skipping. Exceptions to policy-as-code rules (Checkov) should sit next to the resource with a justification and in a metric, so that an exception does not become a habit.
