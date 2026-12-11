---
title: "My first cluster is up, without an open door"
date: 2026-12-09
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
sourceHash: "99c89a49e160e52e"
machineTranslated: true
---

Since yesterday, fruehlux has been running a Kubernetes cluster. `kubectl get nodes` shows
one node in the `Ready` state. It was created entirely from code; the pipeline set it up
after a merge, not me by hand.

## What I built

A server at Hetzner in Helsinki, where k3s is installed on first start, a slim Kubernetes
distribution. The small, inexpensive server types have been sold out at Hetzner for months.
So I compared alternatives in France and Germany and stayed with Hetzner: around 17 euros a
month for 2 CPUs and 4 GB of RAM.

Pull requests show only what would change, with read access. The pipeline may only write
after the merge. There are no saved cloud keys for this any more: GitHub issues a short-lived
credential for each run, which AWS and Tailscale verify. Budget alerts at AWS and Hetzner
let me know before the costs start to hurt.

## No open door

The decision that mattered most to me: the server has no open port for administration. The
firewall only allows ping. Access is via Tailscale, a private network between my phone and
the server that the server sets up on its own. Changes anyway go through GitHub; Tailscale is
only there for checking in and for emergencies.

## What did not go smoothly

The first setup took three attempts. Once, permissions were missing in AWS. Once, GitHub had
changed the format of its credentials for new repositories, and AWS rejected them. And
Tailscale needed a value that had been overlooked during the build. Each time, the pipeline
stopped cleanly before anything wrong could be created, and that is exactly what it is for.
The lessons are now in the runbook.

## What I take from this

Initial setup across three providers was the most tedious part, and it is hardly possible to
test in advance. What comes after that is simple: a change means a pull request, a tear-down
means a click. Next, I want my applications to come onto the cluster from the repository on
their own.
