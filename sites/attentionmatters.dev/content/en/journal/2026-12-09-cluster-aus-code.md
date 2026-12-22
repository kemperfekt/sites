---
title: "My first cluster is up, without an open door"
description: "How fruehlux builds a k3s cluster on Hetzner via a Terraform pipeline, with OIDC instead of stored AWS keys and Tailscale instead of an open port."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
sourceHash: "2edbbfbee5686736"
machineTranslated: true
---

## Context

A server that lets nobody in is hard to attack. For fruehlux, the first {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster was meant to be created entirely from code, set up by the pipeline after a merge and not by me by hand. Hetzner’s small, affordable server types had been sold out for months, so we compared alternatives. I stayed with Hetzner, using a server with 2 CPUs and 4 GB of RAM.

## Approach

We set up a server in Helsinki with {{< g "terraform" >}}Terraform{{< /g >}}, and k3s is installed on it at first boot, a slim Kubernetes distribution. Pull requests show only with read access what would change, and only after the merge is the pipeline allowed to write. No keys are stored for AWS and Tailscale: GitHub issues a short-lived credential for each run via {{< g "oidc" >}}OIDC{{< /g >}}, which AWS and Tailscale verify. Budget alerts from AWS and Hetzner report back before the costs start to hurt.

What mattered most to me was that the server has no open port for administration and that the firewall only allows ping through. Access happens via Tailscale, a private network between my phone and the server that the server establishes on its own. Changes still go through GitHub anyway; Tailscale is only there for checking things and for emergencies.

## Result

On 8 December, `kubectl get nodes` showed one node in the `Ready` state. Until then, there were admittedly three failed attempts: once AWS permissions were missing, once GitHub had changed the format of its credentials for new repositories, and once Tailscale was missing a setting. Each time, the pipeline stopped cleanly before anything wrong could be created, and the lessons are now in the {{< g "runbook" >}}Runbook{{< /g >}}. Since then, a change means a pull request and a tear-down means one click.

**What I take from this:** Infrastructure as Code with Terraform in a pipeline (plan on pull request, apply after merge) and OIDC instead of stored cloud keys, where the provider supports it, make changes traceable. A zero-trust access model over an overlay network like Tailscale replaces open management ports. By contrast, first-time setup across multiple providers is hardly testable in advance and needs a runbook.
