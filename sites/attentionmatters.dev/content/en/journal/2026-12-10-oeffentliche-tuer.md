---
title: "The cluster gets a public door"
description: "How fruehlux opens websites with HTTPS using Primary IPs, Traefik and cert-manager, and why a harmless Terraform plan almost stopped the server."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy", "terraform"]
sourceHash: "8608c592fd0f82bd"
machineTranslated: true
---

## Context

An address that changes every time something is rebuilt is no use as an entrance, just as little as a house number that changes with every renovation: then no letter carrier can find it any more. Until 10 December, my cluster was not reachable from the outside, and now several websites with their own domain were to run on it. According to ADR-0018, that needed a fixed address, an entrance that routes requests by domain, and certificates for HTTPS. At Hetzner, though, the address is tied to the server, and mine is regularly rebuilt. On top of that came WuffChat, which calls a language model for every message and was at first supposed to be reachable only by me.

## Approach

The addresses are now separate resources in {{< g "terraform" >}}Terraform{{< /g >}}, so-called Primary IPs, which survive a rebuild and are protected against deletion. A load balancer would have solved that too, but with an extra component and a hidden visitor address.

Taking over the existing addresses was the tricky part. The Terraform plan in the pull request showed a harmless-looking change to the server, but the Hetzner provider code said that to do that it would shut down the server and detach the address. So we deliberately had that field ignored, and the merge rule was: if the plan shows any change to the server, it does not get merged.

We use Traefik as the entrance, which runs with k3s anyway. ingress-nginx, long the usual choice, has not been maintained since March 2026. Traefik redirects to HTTPS, sets security headers and forwards the real visitor address. cert-manager gets the certificates from Let's Encrypt, and every new domain starts with a staging certificate so that an error does not run into the limits. oauth2-proxy is meant to protect unfinished applications (ADR-0019); it lets only my GitHub account through and can be switched on and off with a single line.

## Result

That same evening, attentionmatters.dev was running with a valid certificate, and wuffchat.de stayed closed to visitors because the login was still missing its credentials. Since then, a new website is just a folder in the repository and a DNS entry, and a platform contract describes what the platform provides and what each application has to bring. The cluster administration remains closed.

**What I take away from this:** A Terraform plan shows what changes, but not always what the provider does to make it happen. For stateful resources, that calls for a look at the provider code and a hard merge rule. For ingress on a small cluster, Traefik and cert-manager are enough, with cert-manager checking every new domain first with a staging certificate.
