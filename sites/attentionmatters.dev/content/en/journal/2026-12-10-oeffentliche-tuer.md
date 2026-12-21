---
title: "The cluster gets a public door"
description: "How fruehlux opens websites over HTTPS with Primary IPs, Traefik, cert-manager and oauth2-proxy, and why a harmless Terraform plan almost stopped the server."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy", "terraform"]
sourceHash: "75eae715aa9f7865"
machineTranslated: true
---

## Context

An address that changes every time a system is rebuilt is no use as an entrance, just as little as a house number that changes every time the house is altered: then no postman can find it any more. Until 10 December, my cluster was not reachable from outside, and now several websites with their own domains were meant to run on it. According to ADR-0018, that needed a fixed address, an entrance that routes requests by domain, and certificates for HTTPS. On Hetzner, though, the address is tied to the server, and I rebuild that regularly. Then there was WuffChat, which calls a language model for every message and was first of all supposed to be reachable only for me.

## Approach

The addresses are now separate resources in Terraform, so-called Primary IPs, which survive a rebuild and are protected against deletion. A load balancer would have solved this too, but with an extra component and a hidden visitor address.

Taking over the existing addresses was tricky. The Terraform plan in the pull request showed a seemingly harmless change to the server, but the Hetzner provider code said that, for this, it would shut the server down and remove the address. We therefore deliberately had that field ignored, and the merge rule was: if the plan shows any change to the server, it does not get merged.

For the entrance we use Traefik, which is already included with k3s anyway, because ingress-nginx has not been maintained since March 2026. Traefik redirects to HTTPS, sets security headers and passes on the real visitor address. cert-manager fetches the certificates from Let's Encrypt, and every new domain starts with a staging certificate so that an error does not run into the limits. Unfinished applications are protected by oauth2-proxy (ADR-0019), which lets through only my GitHub account with two-factor authentication and can be switched on and off with a single line.

## Result

That same evening, attentionmatters.dev was running with a valid certificate, and wuffchat.de was sitting behind the login. Since then, a new website is just a folder in the repository and a DNS entry, and a platform contract describes what the platform provides and what each application must bring. The management of the cluster remains closed.

In one respect the house-door image falls short: a door is either open or shut. Here, the entrance decides separately for each domain who may come in, and the management of the cluster has no door to the outside at all.

**What I take away from this:** A Terraform plan shows what changes, but not always what the provider does to make that happen. For stateful resources, you also need a look at the provider code and a hard merge rule. For ingress on a small cluster, Traefik, cert-manager with staging certificates and oauth2-proxy as access protection are enough.
