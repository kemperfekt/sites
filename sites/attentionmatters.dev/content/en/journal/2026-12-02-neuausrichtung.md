---
title: "First the hut, then the summit"
description: "Why fruehlux shrank back to a small MVP after nine months’ pause: k3s on Hetzner instead of EKS, captured in four ADRs."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
sourceHash: "cd9ee0d579ecc3b1"
machineTranslated: true
---

## Context

A big vision is motivating, but it cannot be finished. In February, the foundation of fruehlux was in place: {{< g "terraform" >}}Terraform{{< /g >}} state in S3, least-privilege IAM, a devcontainer and an {{< g "adr" >}}ADR{{< /g >}} process. Built on top of that was a vision across five epics, from the {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform to AI workloads, and on to DORA, NIS2 and ISO 27001 as policy-as-code. Then the project paused for nine months, and when I picked it up again, the honest question was whether I would finish it in the foreseeable future.

If you plan the whole mountain range at once, you rarely reach the top. That is why mountaineers set themselves a day’s goal, a hut they can reach today, and plan the summit from there.

## Approach

My goal is more concrete today: fruehlux will be my own cloud platform, built with infrastructure as code, and my own applications will run on it. From that, we derived four decisions, each as its own ADR.

ADR-0008 trims things down to a small public MVP: CI with security checks, a cluster from code, {{< g "gitops" >}}GitOps{{< /g >}}, basic observability and a public URL. Regulatories becomes its own, later project. ADR-0009 chooses k3s on a Hetzner server instead of EKS, because a single, simple server is enough for a small platform, and managed Kubernetes would add more operations than it takes away. ADR-0010 replaces the old multiple-choice tests, which were time-consuming and did not stick, with a briefing for each technology, which I then explain in my own words. And ADR-0011 corrects a mistake: the old decision described state locking with DynamoDB, but none had actually been built, so the locking now happens directly in S3.

## Result

A vision with no end became a hut within reach: an MVP with six testable points and a deadline at the turn of the year. The rest has not been dropped; it is on the roadmap under “later”. Looking back, the correction in ADR-0011 was almost the most important find: documentation and reality had quietly drifted apart.

**What I take away from this:** An MVP with a few testable criteria beats a roadmap with many epics, because it can be finished. When choosing a platform, simplicity (k3s on a server instead of managed Kubernetes) matters more than size, and ADRs must be checked against what has actually been built, not just written.
