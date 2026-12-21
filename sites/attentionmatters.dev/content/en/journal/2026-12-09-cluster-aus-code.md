---
title: "My first cluster is up, without an open door"
description: "How fruehlux builds a k3s cluster on Hetzner via a Terraform pipeline, with OIDC instead of cloud keys and Tailscale instead of an open port."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
sourceHash: "0d1f44d5c069664b"
machineTranslated: true
---

## Context

A server that lets nobody in is hard to attack. For fruehlux, the first {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster was meant to come entirely from code, created by the pipeline after a merge and not by me by hand. Hetzner’s small, low-cost server types had been sold out for months, so we compared alternatives in France and Germany. I stayed with Hetzner, with a server with 2 CPUs and 4 GB of RAM.

## Approach

We set up a server in Helsinki using {{< g "terraform" >}}Terraform{{< /g >}}, and k3s is installed on first boot, a lightweight Kubernetes distribution. Pull requests show only with read rights what would change, and only after the merge may the pipeline write. There are no stored cloud keys for this: GitHub issues a short-lived credential per run via {{< g "oidc" >}}OIDC{{< /g >}}, which AWS and Tailscale verify. Budget alerts from AWS and Hetzner notify us before the costs start to hurt.

What mattered most to me was that the server has no open port for administration and the firewall only allows ping in. Access is via Tailscale, a private network between my phone and the server, which the server sets up on its own. Changes happen through GitHub anyway; Tailscale is only there for checking things and for emergencies.

## Result

On 8 December, `kubectl get nodes` showed one node in the `Ready` state. Until then, it took three attempts, to be honest: once AWS permissions were missing, once GitHub had changed the format of its credentials for new repositories, and once Tailscale was missing a setting. Each time, the pipeline stopped cleanly before anything wrong was created, and the lessons are now in the {{< g "runbook" >}}Runbook{{< /g >}}. Since then, a change means a pull request and a tear-down means one click.

There is one place where the house-without-a-door image falls short: such a house would not be habitable. The server is still reachable because it sets up the connection to the private network on its own, and changes come through the pipeline.

**What I take away from this:** Infrastructure as Code with Terraform in a pipeline (plan on pull request, apply after merge) and OIDC instead of stored cloud keys makes changes traceable. Zero-trust access over an overlay network such as Tailscale replaces open management ports. The initial setup across several providers, by contrast, can hardly be tested in advance and needs a runbook.
