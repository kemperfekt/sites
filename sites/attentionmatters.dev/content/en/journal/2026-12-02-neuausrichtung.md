---
title: "First the hut, then the summit"
description: "Why fruehlux shrank to a small MVP after nine months’ break: k3s on Hetzner instead of EKS, captured in four ADRs."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
sourceHash: "2f4d0a25e0537b74"
machineTranslated: true
---

## Context

A big vision is motivating, but it cannot be finished. In February, the foundation of fruehlux was in place: Terraform state in S3, least-privilege IAM, a devcontainer and an ADR process. Above that, a vision stretched across five epics, from the Kubernetes platform through AI workloads to DORA, NIS2 and ISO 27001 as policy as code. Then the project rested for nine months, and when I picked it up again, the honest question was whether I would be able to finish it in the foreseeable future.

If you plan the whole mountain range at once, you rarely reach the top. That is why mountaineers set themselves a day’s goal, a hut they can reach today, and plan the summit from there.

## Approach

My goal today is more concrete: fruehlux will be my own cloud platform, built with infrastructure as code, and my own applications will run on it. From that, we derived four decisions, each as its own ADR.

ADR-0008 trims things down to a small, public MVP: CI with security checks, a cluster from code, GitOps, basic observability and a public URL. Regulation becomes its own later project. ADR-0009 chooses k3s on a Hetzner server instead of EKS, because a single, simple server is enough for a small platform and managed Kubernetes would bring more operations than it takes away. ADR-0010 replaces the old multiple-choice tests, which were time-consuming and did not stick, with a briefing for each technology that I then explain in my own words. And ADR-0011 corrects a mistake: the old decision described state locking with DynamoDB, but none had actually been built, so the locking now comes directly in S3.

## Result

A vision without an end became a hut within reach: an MVP with six testable points and a deadline, the turn of the year. The rest has not been removed; it sits on the roadmap under “later”. In hindsight, the correction in ADR-0011 was almost the most important discovery: documentation and reality had quietly drifted apart.

One part of the image does not quite fit: on a mountain, the summit stays the same. With fruehlux, the goal may change along the way, and that is why the rest is deliberately left open under “later”.

**What I take away from this:** An MVP with a few testable criteria beats a roadmap with many epics, because it can be finished. When choosing a platform, simplicity (k3s on a server instead of managed Kubernetes) matters more than size, and ADRs must be checked against the built state, not just written.
