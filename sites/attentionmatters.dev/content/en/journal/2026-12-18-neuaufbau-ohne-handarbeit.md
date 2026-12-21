---
title: "A key no one copies any more"
description: "How we automated the rebuild of the fruehlux cluster: a fixed SOPS key for the platform, sealed with AWS KMS and applied by the pipeline."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "postmortem"]
sourceHash: "dac9056887552519"
machineTranslated: true
---

## Context

On 11 December, after a planned rebuild of the cluster, none of my sites was reachable for about half an hour. I noticed it because of a certificate warning in the browser. The cause was a single value I had copied by hand.

The application secrets at fruehlux are stored encrypted in the repository, and Flux decrypts them in the cluster with SOPS. Until now, every new server generated its own key for this. After each rebuild, I therefore had to read it out over SSH, enter it into GitHub and have everything re-encrypted. On my phone and under time pressure, an old value slipped through, Flux could not decrypt anything, and not a single app was rolled out.

## Approach

It was like a hotel having to re-cut all room keys after every refurbishment and hand them out at reception. First, we wrote a postmortem, without looking for blame. The direct cause was the old value. The real cause was that a person had to copy a value and nobody checked whether it matched the cluster.

We then weighed up the options. If the key stays per server, everything has to be re-encrypted after every rebuild. If, instead, there is a fixed key for the platform, the question is where to keep it safely. A GitHub secret is common for small platforms. But I would still have had to add it manually once, and access to it is not logged. So I chose AWS KMS: the key is stored sealed in the repository, only the pipeline’s apply role may unseal it, and every access is recorded in CloudTrail. The trust anchor is the OIDC connection between GitHub and AWS, which was already in place.

Along the way, we noticed the next bit of manual work. The AWS bootstrap needed a temporary access key for each run, and on my phone I mixed up the ID and secret (admittedly four times). Today it also runs via an OIDC role and only starts after my approval.

## Outcome

A rebuild is now one click on *Destroy* and one on *Terraform*. The pipeline loads the key into the cluster via Tailscale and only turns green when Flux reports all building blocks as ready. On the first test, it was red because of a login building block that no app still used. The new check made it visible, so we removed it.

The hotel analogy falls short in one place: there, a master key in the safe is enough. At fruehlux, the fixed key is sealed in the repository, and only the pipeline may open the seal.

**What I take away from this:** Every value a person copies during a deployment is an error waiting to happen. Secrets management with a fixed key sealed by KMS, and a readiness check in the deployment, replace this manual work, and a Secret Zero only remains where trust already exists, such as with OIDC.
