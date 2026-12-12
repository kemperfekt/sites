---
title: "The cluster gets a public door"
description: "How fruehlux opens websites with HTTPS using Primary IPs, Traefik, cert-manager and oauth2-proxy, and why a harmless-looking Terraform plan nearly stopped the server."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy", "terraform"]
sourceHash: "aaa3d6fbab1c19df"
machineTranslated: true
---

## Context

An address that changes every time I rebuild something is no good as an entrance. Until 10 December, my cluster was not reachable from outside, and now several websites with their own domains were supposed to run on it. According to ADR-0018, that needed a fixed address, an entrance that distributes requests by domain, and certificates for HTTPS. But at Hetzner, the address hangs off the server, and I rebuild that regularly. On top of that came WuffChat, which costs money for every message and at first should only be reachable by me.

## Approach

The addresses are now separate resources in Terraform, called Primary IPs, which survive a rebuild, are protected against deletion, and do not cost anything extra. A load balancer would have solved this too, but for around 6 euros a month and with a hidden visitor address.

Taking over the running addresses was the tricky part. The Terraform plan in the pull request showed a change to the server that looked harmless, but the Hetzner provider code said it would shut the server down and detach the address to do it. So we deliberately had that field ignored, and the merge rule was: if the plan shows any change to the server, it does not get merged.

As the entrance we use Traefik, which already runs with k3s anyway, because ingress-nginx has not been maintained since March 2026. Traefik redirects to HTTPS, sets security headers and forwards the real visitor address. cert-manager gets the certificates from Let's Encrypt, and every new domain starts with a test certificate so that a mistake does not run into the limits. Unfinished applications are protected by oauth2-proxy (ADR-0019), which lets through only my GitHub account with two-factor authentication and can be switched on and off with a single line.

## Result

That same evening, attentionmatters.dev was running with a valid certificate, and wuffchat.de was sitting behind the login. Since then, a new website is just a folder in the repository and a DNS entry, and a platform contract describes what the platform provides and what each application has to bring. The cluster administration remains closed.

**What I take away from this:** A Terraform plan shows what changes, but not always what the provider does to make it happen. For stateful resources, that needs a look into the provider code and a strict merge rule. For ingress on a small cluster, Traefik, cert-manager with staging certificates and oauth2-proxy as access protection are enough.
