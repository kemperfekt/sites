---
title: "First the hut, then the summit"
description: "Why fruehlux shrank to a small MVP after nine months’ pause: k3s on Hetzner instead of EKS, set out in four ADRs."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
sourceHash: "c9c99963566cc584"
machineTranslated: true
---

## Context

A big vision is motivating, but it cannot be completed. In February, the foundation of fruehlux was in place: {{< g "terraform" >}}Terraform{{< /g >}} state in S3, least-privilege IAM, a devcontainer and an {{< g "adr" >}}ADR{{< /g >}} process. Above that stretched a vision across five epics, from the {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform to AI workloads and on to DORA, NIS2 and ISO 27001 as policy as code. Then the project rested for nine months, and when I picked it up again the honest question was whether I would finish it in the foreseeable future.

If you plan the whole mountain range at once, you rarely reach the top. Climbers therefore set themselves a day’s goal, a hut they can reach today, and plan the summit from there.

## Approach

My goal today is more concrete: fruehlux will be my own cloud platform, built with Infrastructure as Code, and my own applications will run on it. From that we derived four decisions, each as its own ADR.

ADR-0008 trims this down to a small, public MVP: CI with security checks, the cluster from code, {{< g "gitops" >}}GitOps{{< /g >}}, basic observability and a public URL. Regulation becomes a separate, later project. ADR-0009 chooses k3s on a Hetzner server instead of EKS, because the platform should be permanently reachable and a single server is enough for that, even if we then have to run k3s ourselves. ADR-0010 replaces the old multiple-choice tests, which were time-consuming and did not stick, with a briefing for each technology, which I then explain in my own words. And ADR-0011 corrects a mistake: the old decision described state locking with DynamoDB, but none had actually been built, so the locking now comes directly in S3.

## Result

A vision without an end became a hut within reach: an MVP with six testable points and a deadline, the turn of the year. The rest has not been cut; it sits on the roadmap under “later”. In hindsight, the correction in ADR-0011 was almost the most important find: documentation and reality had quietly drifted apart.

**What I take from this:** An MVP with a few testable criteria beats a roadmap across many epics, because it can be finished. When choosing the platform, the purpose (here, a permanently reachable server with k3s instead of managed Kubernetes) matters more than the size, and ADRs must be checked against the built state, not just written.
