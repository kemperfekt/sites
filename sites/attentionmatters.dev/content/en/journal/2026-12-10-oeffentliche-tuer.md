---
title: "The cluster gets a public door"
description: "How fruehlux opens websites with HTTPS using Primary IPs, Traefik, cert-manager and oauth2-proxy, and why a harmless Terraform plan nearly stopped the server."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy", "terraform"]
sourceHash: "b233aa948c80310c"
machineTranslated: true
---

## Context

An address that changes with every rebuild is no use as an entrance, just as little as a house number that changes with every renovation: then no postie can find it any more. By 10 December, my cluster was not reachable from outside, and now several websites with their own domains were supposed to run on it. According to ADR-0018, that needed a fixed address, an entrance that routes requests by domain, and certificates for HTTPS. At Hetzner, though, the address hangs off the server, and mine is rebuilt regularly. On top of that came WuffChat, which calls a language model for every message and was meant to be reachable only for me at first.

## Approach

The addresses are now separate resources in {{< g "terraform" >}}Terraform{{< /g >}}, so-called Primary IPs, which survive a rebuild and are protected against deletion. A load balancer would have solved that too, but with an extra component and a hidden visitor address.

Taking over the live addresses was delicate. The Terraform plan in the pull request showed a change to the server that looked harmless, but the Hetzner provider code said it would power off the server and remove the address to make it happen. So we deliberately told Terraform to ignore that field, and the merge rule was: if the plan shows any change to the server at all, it does not get merged.

As the entrance, we use Traefik, which runs with k3s anyway, because ingress-nginx has not been maintained since March 2026. Traefik redirects to HTTPS, sets security headers and passes on the real visitor address. cert-manager fetches the certificates from Let's Encrypt, and every new domain starts with a test certificate so that an error does not run into the limits. oauth2-proxy (ADR-0019) protects unfinished applications; it only lets through my GitHub account with two-factor authentication, and can be switched on and off with a single line.

## Outcome

That same evening, attentionmatters.dev was running with a valid certificate, and wuffchat.de was behind the login. Since then, a new website is just a folder in the repository and a DNS entry, and a platform contract describes what the platform provides and what each application must bring with it. The cluster management stays closed.

In one respect, the front-door image does not quite fit: a door is either open or closed. Here, the entrance decides separately for each domain who may come in, and cluster management does not have a door to the outside at all.

**What I take away from this:** A Terraform plan shows what changes, but not always what the provider does to make it happen. For stateful resources, that calls for a look at the provider code and a strict merge rule. For ingress on a small cluster, Traefik, cert-manager with staging certificates and oauth2-proxy as access protection are enough.
