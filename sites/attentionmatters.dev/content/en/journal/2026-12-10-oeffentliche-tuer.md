---
title: "The cluster gets a public door"
date: 2026-12-10
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy"]
sourceHash: "c9dab3d2b5a2cef6"
machineTranslated: true
---

Until 10 December, my cluster was not reachable from outside; the firewall only allowed
ping through. Since then, websites with their own name and valid certificate have been
coming in from the internet, and anything that is not yet approved sits behind a GitHub login.

## Context

Several independent websites are meant to run on the platform, each under its own
domain: the project pages, my homepage, and WuffChat. That needs three things that we
decided on in ADR-0018: a fixed address, an entry point that routes requests by domain,
and certificates for HTTPS. The address was the real problem, because at Hetzner it is
tied to the server and changes with every rebuild, and I regularly rebuild the server,
because that is the only way Terraform applies changes to the start-up configuration.
Each time, I would then have had to adjust the DNS records, and the sites would have
been down for as long.

There was also a second question: every message sent through WuffChat costs money for
the language model, and it was still in testing. An application like that should be on
the internet, but at first only for me.

## Approach

The addresses are now separate resources in Terraform, so-called Primary IPs, which
survive a server rebuild and are protected against accidental deletion. They cost
nothing extra to run. A load balancer would have solved it too, but for around 6 euros
a month and with an extra station that hides the visitors' real address.

Taking over the existing addresses was the interesting part. The first plan in the pull
request, in other words the preview of what Terraform would do, showed a harmless-looking
change to the server. But in the Hetzner provider code it said that to do this, it would
shut the server down, detach the address and try to delete it. So we deliberately had
Terraform ignore that field, and the rule for merging was: if the plan shows any change
to the server, it does not get merged.

As the entry point, we use Traefik, which already runs with k3s. The long-standing
standard solution, ingress-nginx, has not been maintained since March 2026, and Envoy
Gateway would only have used memory at this scale. Traefik redirects HTTP to HTTPS, adds
security headers to every route, and passes on the real visitor address, which WuffChat
needs for its limits. cert-manager fetches the certificates from Let's Encrypt and
renews them on its own, visible as normal Kubernetes objects. Every new domain starts
with a test certificate and only then switches to the real one, so that a mistake does
not run into Let's Encrypt's limits.

For protecting unfinished applications, we compared four approaches in ADR-0019 and
chose oauth2-proxy: a small service in front of the application that only lets through
my GitHub account, with its two-factor login and without a separate password. An
application turns it on with one line, and it is released when that line disappears again.

## Result

That same evening, attentionmatters.dev was running with a valid certificate,
attentionmatters.de redirects there, and wuffchat.de stood behind the login. Since
then, a new website has just been a folder in the repository and a DNS record; the
platform itself no longer needs to change for it. What the platform provides and what
each application has to bring is now set out in a platform contract. Cluster management
remains closed; only the ports for websites are open.
