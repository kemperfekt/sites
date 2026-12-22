---
title: "A key no one copies any more"
description: "How we automated the rebuild of the fruehlux cluster: a fixed SOPS key for the platform, sealed with AWS KMS, deployed by the pipeline."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "postmortem"]
sourceHash: "844a2c73a5584b22"
machineTranslated: true
---

## Context

On 11 December, after a planned rebuild of the cluster, none of my sites was properly reachable for about half an hour. I noticed it because of a certificate warning in the browser. The cause was a single value that had to be copied across by hand.

The application secrets are stored encrypted in the fruehlux repository, and {{< g "flux" >}}Flux{{< /g >}} decrypts them in the cluster with {{< g "sops" >}}SOPS{{< /g >}}. Until then, each new server generated its own key for this. After every rebuild, I therefore had to read it out over SSH, add it to GitHub and have everything re-encrypted. On my phone and under time pressure, an old value slipped through, Flux could not decrypt anything, and not a single app rolled out.

## Approach

It was as if a hotel had to recut every room key after each renovation and hand them out manually at reception. First, we wrote a {{< g "post-mortem" >}}post-mortem{{< /g >}}, without looking for someone to blame. The direct cause was the old value. The real cause was that a person had to copy a value and nobody checked whether it matched the cluster.

After that, we weighed up the options. If the key stays per server, everything has to be re-encrypted after every rebuild. But if there is a fixed key for the platform, the question is where it can be kept safely. A GitHub secret is common for smaller platforms. But I would have had to enter it manually once, and access to it is not logged. So I opted for AWS KMS: the key lives sealed in the repository, only the pipeline’s apply role may unseal it, and every access is recorded in CloudTrail. The trust anchor is the {{< g "oidc" >}}OIDC{{< /g >}} connection between GitHub and AWS, which was already there.

Along the way, we noticed the next bit of manual work. The AWS bootstrap needed a temporary access key for each run, and on my phone I mixed up values and entered them in the wrong place (to be fair, it took four attempts). Today that now runs via an OIDC role too and only starts after my approval.

## Result

A rebuild is now one click on *Destroy* and one on *{{< g "terraform" >}}Terraform{{< /g >}}*. The pipeline deploys the key into the cluster via Tailscale and only turns green when Flux reports all components as ready. On the first run with the sealed key, it was red, because of a login component that no app used any more. The new check no longer let it through, so we removed it. The first complete rebuild this way still lies ahead.

**What I take away from this:** Every value a person copies during a deployment is a mistake waiting to happen. Secrets management with a fixed key sealed with KMS, and a readiness check in the deployment, replace that manual work, and a secret zero stays only where trust already exists, such as with OIDC.
