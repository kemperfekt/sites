---
title: "My first cluster is up, without an open door"
description: "How fruehlux builds a k3s cluster on Hetzner via a Terraform pipeline, with OIDC instead of cloud keys and Tailscale instead of an open port."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
sourceHash: "383dbfdb1c8986cc"
machineTranslated: true
---

## Context

A server that lets nobody in is hard to attack. For fruehlux, the first Kubernetes cluster was meant to come entirely from code, created by the pipeline after a merge and not by me by hand. The small, affordable server types at Hetzner had been sold out for months, so we compared alternatives in France and Germany. I stayed with Hetzner, at around 17 euros a month for 2 CPUs and 4 GB of RAM.

## Approach

We created a server in Helsinki with Terraform, and on first start it installs k3s, a lean Kubernetes distribution. Pull requests only show, with read-only rights, what would change, and only after the merge may the pipeline write. There are no stored cloud keys for this: GitHub issues a short-lived credential for each run via OIDC, which AWS and Tailscale verify. Budget alerts at AWS and Hetzner let us know before the costs start to hurt.

What mattered most to me was that the server has no open port for administration and that the firewall only lets ping through. Access happens via Tailscale, a private network between my phone and the server, which the server sets up itself. Changes happen through GitHub anyway; Tailscale is only there for checking things and for emergencies.

## Result

On 8 December, `kubectl get nodes` showed a node in the `Ready` state. To get there took, admittedly, three attempts: once AWS permissions were missing, once GitHub had changed the format of its credentials for new repositories, and once Tailscale was missing a setting. Each time, the pipeline stopped cleanly before anything wrong could be created, and the lessons are now in the runbook. Since then, a change means a pull request, and tearing everything down means one click.

**What I take from this:** Infrastructure as Code with Terraform in a pipeline (plan on pull request, apply after merge) and OIDC instead of stored cloud keys make changes traceable. Zero-trust access via an overlay network like Tailscale replaces open management ports. Initial setup across several providers, on the other hand, can hardly be tested in advance and needs a runbook.
