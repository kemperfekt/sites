---
title: "Less vision, a goal I can finish"
description: "Why fruehlux shrank to a small MVP after nine months’ pause: k3s on Hetzner instead of EKS, captured in four ADRs."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
sourceHash: "3bbb815bbb1e0e31"
machineTranslated: true
---

## Context

A big vision is motivating, but it cannot be finished. In February, the foundations of fruehlux were in place: Terraform state in S3, IAM with least privilege, a devcontainer and an ADR process. Above that sat a vision across five epics, from the Kubernetes platform to AI workloads to DORA, NIS2 and ISO 27001 as policy as code. Then the project rested for nine months, and when I picked it up again, the honest question was whether I would be able to finish it in the foreseeable future.

## Approach

My goal today is more concrete: fruehlux will be my own cloud platform, built with Infrastructure as Code, and my own applications will run on it. From that, we derived four decisions, each as its own ADR.

ADR-0008 cuts down to a small, public MVP: CI with security checks, a cluster from code, GitOps, basic observability and a public URL. Regulatory compliance becomes its own later project. ADR-0009 chooses k3s on a Hetzner server instead of EKS, for around 10 to 12 euros a month instead of permanently over 150 euros or constant setup and teardown. ADR-0010 replaces the old multiple-choice tests, which were time-consuming and did not stick, with a briefing for each technology that I then explain in my own words. And ADR-0011 corrects a mistake: the old decision described state locking with DynamoDB, but nothing of the sort had actually been built, so the locking now comes directly in S3.

## Result

A vision without an end became an MVP with six verifiable points and a deadline: the turn of the year. The rest has not been deleted; it sits on the roadmap under “later”. In hindsight, the correction in ADR-0011 was almost the most important find: documentation and reality had silently drifted apart.

**What I take from this:** An MVP with a few verifiable criteria beats a roadmap with many epics, because it can be finished. When choosing the platform, operating costs and simplicity (k3s on a single server instead of managed Kubernetes) matter more than size, and ADRs must be checked against the built state, not just written.
