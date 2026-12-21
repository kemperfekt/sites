---
title: "A key nobody copies any more"
description: "How we automated the rebuild of the fruehlux cluster: a fixed SOPS key for the platform, sealed with AWS KMS and applied by the pipeline."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "postmortem"]
sourceHash: "3025dfecf0dfc124"
machineTranslated: true
---

## Context

On 11 December, after a planned rebuild of the cluster, none of my sites was reachable for about half an hour. I noticed because the browser showed a certificate warning. The cause was a single value that I had copied by hand.

The application secrets at fruehlux are stored encrypted in the repository, and {{< g "flux" >}}Flux{{< /g >}} decrypts them in the cluster with {{< g "sops" >}}SOPS{{< /g >}}. Until then, each new server created its own key for this. After every rebuild, I therefore had to read it out over SSH, enter it in GitHub and have everything encrypted again. On my phone and under time pressure, an old value slipped through, Flux could not decrypt anything and did not roll out a single app.

## Approach

It was as if a hotel had to re-cut every room key after each renovation and hand them out manually at reception. First, we wrote a {{< g "post-mortem" >}}post-mortem{{< /g >}}, and without looking for blame. The direct cause was the old value. The real cause was that a person had to copy a value and no one checked whether it matched the cluster.

After that, we weighed up the options. If the key stays per server, everything has to be re-encrypted after every rebuild. If, on the other hand, there is a fixed key for the platform, the question is where it can be kept safely. A GitHub secret is common on small platforms. But I would have had to add it manually once, and access to it is not logged. So I chose AWS KMS: the key is stored sealed in the repository, only the pipeline’s apply role may unseal it, and every access is recorded in CloudTrail. The trust anchor is the {{< g "oidc" >}}OIDC{{< /g >}} connection between GitHub and AWS, which was already there anyway.

Along the way, we noticed the next bit of manual work. The AWS bootstrap needed a temporary access key for each run, and on my phone I mixed up the ID and secret while doing it (to be fair, four times). Today it also runs via an OIDC role and starts only after my approval.

## Outcome

A rebuild is now a click on *Destroy* and one on *{{< g "terraform" >}}Terraform{{< /g >}}*. The pipeline applies the key to the cluster over Tailscale and only turns green when Flux reports all building blocks as ready. On the first test it was red, because of a login component that no app used any more. The new check made it visible, so we removed it.

One part of the hotel image falls short: there, a master key in the safe is enough. At fruehlux, the fixed key is sealed in the repository, and only the pipeline may open the seal.

**What I take away from this:** Every value a person copies during a deployment is an error waiting to happen. Secrets management with a fixed key sealed with KMS, and a readiness check in the deployment, replace this manual work, and a Secret Zero only remains where trust already exists, such as with OIDC.
