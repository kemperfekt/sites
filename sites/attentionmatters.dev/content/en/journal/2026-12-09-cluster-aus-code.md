---
title: "My first cluster is up, with no open door"
description: "How fruehlux builds a k3s cluster on Hetzner with a Terraform pipeline, using OIDC instead of cloud keys and Tailscale instead of an open port."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
sourceHash: "090b2b9244ae6f67"
machineTranslated: true
---

## Context

A server that lets nobody in is hard to attack. For fruehlux, the first Kubernetes cluster was meant to come entirely from code, created by the pipeline after a merge and not by me by hand. The small, inexpensive server types at Hetzner had been sold out for months, so we compared alternatives in France and Germany. I stayed with Hetzner, with a server with 2 CPUs and 4 GB of RAM.

## Approach

We created a server in Helsinki with Terraform, on which k3s, a slim Kubernetes distribution, is installed on first start. Pull requests show only with read rights what would change, and only after the merge may the pipeline write. There are no stored cloud keys for this: GitHub issues a short-lived credential per run via OIDC, which AWS and Tailscale verify. Budget alerts from AWS and Hetzner get in touch before the costs start to hurt.

What mattered most to me was that the server has no open port for administration and that the firewall only lets ping through. Access comes via Tailscale, a private network between my phone and the server, which the server sets up on its own. Changes anyway run through GitHub; Tailscale is only there for checking things and for emergencies.

## Result

On 8 December, `kubectl get nodes` showed a node in the `Ready` state. Up to that point, it took, admittedly, three attempts: once rights were missing in AWS, once GitHub had changed the format of its credentials for new repositories, and once Tailscale was missing a setting. Each time, the pipeline stopped cleanly before anything wrong could be created, and the lessons are now in the runbook. Since then, a change means a pull request and a tear-down means a click.

In one respect, the image of a house without a door falls short: such a house would be uninhabitable. The server still remains reachable because it establishes the connection to the private network on its own, and changes come through the pipeline.

**What I take from this:** Infrastructure as Code with Terraform in a pipeline (plan on pull request, apply after merge) and OIDC instead of stored cloud keys make changes traceable. Zero-trust access via an overlay network like Tailscale replaces open management ports. The initial setup across several providers, on the other hand, can hardly be tested in advance and needs a runbook.
