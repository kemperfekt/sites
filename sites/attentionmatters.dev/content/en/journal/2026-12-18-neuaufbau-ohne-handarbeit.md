---
title: "A key no one copies any more"
description: "How we automated the rebuild of the fruehlux cluster: a fixed SOPS key for the platform, sealed with AWS KMS, applied by the pipeline."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "postmortem"]
sourceHash: "4191fbe8822efbc3"
machineTranslated: true
---

## Context

On 11 December, after a planned rebuild of the cluster, none of my sites was reachable for about half an hour. I noticed it because of a certificate warning in the browser. The cause was a single value that I had copied by hand.

The applications’ secrets are stored encrypted in the repository at fruehlux, and Flux decrypts them in the cluster with SOPS. Until now, every new server created its own key for this. After each rebuild I therefore had to read it out over SSH, enter it into GitHub, and have everything re-encrypted. On my phone and under time pressure, an old value slipped through, Flux could not decrypt anything, and it did not deploy a single app.

## Approach

First we wrote a postmortem, without looking for someone to blame. The direct cause was the old value. The real cause was that a person had to copy a value and nobody checked whether it matched the cluster.

After that, we weighed up the options. If the key stays per server, everything has to be re-encrypted after every rebuild. If there is a fixed key for the platform instead, the question is where it is kept safely. A GitHub secret is common on small platforms. But I would have had to insert it by hand once, and access to it is not logged. So I chose AWS KMS: the key lies sealed in the repository, only the pipeline’s apply role is allowed to unseal it, and every access is recorded in CloudTrail. The trust anchor is the OIDC connection between GitHub and AWS, which was already in place.

Along the way, we noticed the next piece of manual work. The AWS bootstrap needed a temporary access key for every run, and on my phone I mixed up the ID and the secret in the process (admittedly four times). Today it also runs via an OIDC role and only starts after my approval.

## Result

A rebuild is now one click on *Destroy* and one on *Terraform*. The pipeline applies the key to the cluster via Tailscale and only turns green when Flux reports all components as ready. On the first test it was red, because of a login component that no app used any more. The new check made it visible, so we removed it. Like a signpost on a slope, it now shows where things cannot continue, instead of my only noticing at the edge of the drop.

What I take from this: every value a person copies during a deployment is a mistake waiting to happen. Secrets management with a fixed key sealed with KMS, and a readiness check in the deployment, replace that manual work, and a secret zero only remains where trust already exists anyway, for example with OIDC.
