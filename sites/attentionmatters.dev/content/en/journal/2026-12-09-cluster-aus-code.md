---
title: "My first cluster is up, with no open door"
description: "How fruehlux builds a k3s cluster on Hetzner via a Terraform pipeline, with OIDC instead of cloud keys and Tailscale instead of an open port."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
sourceHash: "bf81800bf7acb15f"
machineTranslated: true
---

## Context

A server that lets nobody in is hard to attack. For fruehlux, the first {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster was to be created entirely from code, set up by the pipeline after a merge and not by me by hand. The small, affordable server types at Hetzner had been sold out for months, so we compared alternatives in France and Germany. I stuck with Hetzner, with a server with 2 CPUs and 4 GB RAM.

## Approach

We set up a server in Helsinki using {{< g "terraform" >}}Terraform{{< /g >}}, on which k3s is installed on first start, a lightweight Kubernetes distribution. Pull requests show only with read access what would change, and only after the merge may the pipeline write. There are no stored cloud keys for this: GitHub issues a short-lived credential per run via {{< g "oidc" >}}OIDC{{< /g >}}, which AWS and Tailscale verify. Budget alerts from AWS and Hetzner let us know before the costs hurt.

What mattered most to me was that the server has no open port for administration and that the firewall only allows ping through. Access is via Tailscale, a private network between my phone and the server that the server sets up on its own. Changes run through GitHub anyway; Tailscale is only there for checking in and for emergencies.

## Result

On 8 December, `kubectl get nodes` showed a node in the `Ready` state. Until then it took, admittedly, three attempts: once permissions were missing in AWS, once GitHub had changed the format of its credentials for new repositories, and once Tailscale was missing a detail. Each time the pipeline stopped cleanly before anything wrong could be created, and the lessons are now in the {{< g "runbook" >}}Runbook{{< /g >}}. Since then, one change means one pull request and one teardown means one click.

The server remains reachable because it sets up the connection to the private network on its own and changes come through the pipeline.

**What I take away from this:** Infrastructure as Code with Terraform in a pipeline (plan on pull request, apply after merge) and OIDC instead of stored cloud keys make changes traceable. A zero-trust access model over an overlay network such as Tailscale replaces open management ports. By contrast, first-time setup across multiple providers can hardly be tested in advance and needs a runbook.
