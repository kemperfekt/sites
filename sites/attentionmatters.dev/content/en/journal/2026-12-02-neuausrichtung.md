---
title: "First the hut, then the summit"
description: "Why fruehlux shrank to a small MVP after nine months' pause: k3s on Hetzner instead of EKS, captured in four ADRs."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
sourceHash: "41d9b7298105bd2f"
machineTranslated: true
---

## Context

A big vision is motivating, but it cannot be finished. In February, the foundation of fruehlux was in place: {{< g "terraform" >}}Terraform{{< /g >}} state in S3, least-privilege IAM, a devcontainer, and an {{< g "adr" >}}ADR{{< /g >}} process. Spanning that was a vision across five epics, from the {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform through AI workloads to DORA, NIS2 and ISO 27001 as policy as code. Then the project rested for nine months, and when I picked it up again, the honest question was whether I would finish it in any foreseeable time.

If you plan the whole mountain range at once, you rarely reach the top. Climbers therefore set themselves a day’s goal, a hut they can reach today, and plan the summit from there.

## Approach

My goal is more concrete today: fruehlux will be my own cloud platform, built with infrastructure as code, and my own applications will run on it. From that, we derived four decisions, each as its own ADR.

ADR-0008 trims it down to a small, public MVP: CI with security checks, a cluster from code, {{< g "gitops" >}}GitOps{{< /g >}}, basic observability and a public URL. Regulatory requirements become their own later project. ADR-0009 chooses k3s on a Hetzner server instead of EKS, because a single, simple server is enough for a small platform and managed Kubernetes would bring more operational overhead than it removes. ADR-0010 replaces the old multiple-choice tests, which were labour-intensive and did not stick, with a briefing for each technology that I then explain in my own words. And ADR-0011 corrects a mistake: the old decision described state locking with DynamoDB, but none had actually been built, so locking now comes directly in S3.

## Result

A vision with no end became a hut within reach: an MVP with six verifiable points and a deadline, the turn of the year. The rest is not deleted; it sits on the roadmap under “later”. In hindsight, the correction in ADR-0011 was almost the most important find: documentation and reality had quietly drifted apart.

In one respect, the image falls short: on a mountain, the summit stays the same. With fruehlux, the goal may change along the way, and so the rest is deliberately left open under “later”.

**What I take away from this:** An MVP with a few verifiable criteria beats a roadmap across many epics, because it can be finished. When choosing the platform, simplicity (k3s on a server instead of managed Kubernetes) matters more than size, and ADRs must be checked against what has actually been built, not just written.
