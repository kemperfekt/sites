---
title: "No change without a security gate"
date: 2026-12-06
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy"]
sourceHash: "cd9898f26f85ca40"
machineTranslated: true
---

Story 3 is the first one I led as an architect: I set the goal and the boundaries, the agents built it, the CI checked it. In the end, there was an architecture review in which I had to justify every building block.

## What applies now

No change reaches `main` without passing four checks: Terraform checks formatting and validity, Checkov checks the infrastructure code against security rules, Trivy scans the repository for secrets and known vulnerabilities. And a lock in the Terraform state prevents two runs from changing the infrastructure at the same time.

I deliberately moved „Plan bei Pull Request, Apply nach Merge“ to Story 4. Only then will there be infrastructure that should change the pipeline.

## One entry point for all checks

The same script runs locally and in GitHub. New checks go in there, the protection rules for `main` stay unchanged. If a tool is missing in CI, it stops instead of silently skipping the check.

## Exceptions only with a reason

Checkov also reports best practices that do not fit a small platform. I have consciously accepted six out of 27 checks, for example replicating the state bucket to a second region: it would double the cost, and versioning already protects against loss. Every exception sits with its reason next to the resource in the code, and I track their number in the weekly report. That way, an exception does not become a habit.

## Check tools are a risk too

The most important decision in this story concerns the tools themselves. In March 2026, the official GitHub Action for Trivy was compromised and stole credentials from CI runs. A scanner runs with access to code and later to credentials. If it is compromised, the attacker has a master key. That is why all my check tools run in a fixed version, and their checksum is compared before they start. If it differs, the tool does not start.

I tested the protection: an intentionally inserted AWS key was blocked before it could reach `main`.

## What can go wrong

I have two situations firmly in mind. If the CI is red one morning even though nobody changed code, a vulnerability in a dependency became known overnight. That is intentional. And if Terraform reports „state locked“, I first check whether no other run is still active, and only then unlock it.

## Next step

In Story 4, the cluster is created on Hetzner. Then the pipeline gets real work: it shows with every pull request what would change, and applies it after the merge.
