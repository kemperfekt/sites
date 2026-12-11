---
title: "Reorientation: Less vision, a goal I can finish"
date: 2026-12-02
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp"]
sourceHash: "e9cc2d40cb26383f"
machineTranslated: true
---

## Nine months' pause

In February, the foundation was in place: Terraform state in S3, IAM with least privilege,
a dev container, an ADR process. Built on top of that was a vision across five epics, from
the Kubernetes platform through AI workloads to DORA, NIS2 and ISO 27001 as
policy as code. Then the project rested.

When I picked it up again, the honest question was: what am I actually building this for?
And will I finish it in the foreseeable future?

## What has changed

My goal is more concrete now. fruehlux will be my own cloud platform: built
with infrastructure as code, and my own applications will run on it. And I want to
finish projects, rather than start new ones.

That leads to four decisions, each as its own ADR:

- **ADR-0008: A small MVP, public.** A platform on which applications run
  automatically and reproducibly: CI with security checks, cluster from
  code, GitOps, basic observability, public URL. The regulatory side will be a
  separate, later project. The repository will be public.
- **ADR-0009: k3s on a Hetzner server instead of EKS.** Around 10 to 12 euros a month,
  permanently reachable, German provider. EKS would have cost over 150 euros a month
  or meant constant building up and tearing down.
- **ADR-0010: Learning through briefing and explaining instead of multiple choice.** The old
  tests were time-consuming and did not stick. Now, before each story, there is a
  page per technology, which I then explain in my own words.
- **ADR-0011: State locking directly in S3.** A correction: the old ADR described
  DynamoDB, but no locking was built at all.

## What I take from this

A big vision is motivating, but it cannot be finished. An MVP with six
verifiable points can. The rest is not deleted, it sits on the roadmap under
“later”.

The goal is the turn of the year. This blog will then run on the platform itself.
