---
title: "A key no one copies any more"
description: "How we automated the rebuild of the fruehlux cluster: a fixed SOPS key for the platform, sealed with AWS KMS, rolled out by the pipeline."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "postmortem"]
sourceHash: "af281c2434d13ccf"
machineTranslated: true
---

## Context

On 11 December, after a planned rebuild of the cluster, none of my sites was reachable for about half an hour. I noticed it because of a certificate warning in the browser. The cause was a single value I had copied by hand.

The application secrets at fruehlux are stored encrypted in the repository, and {{< g "flux" >}}Flux{{< /g >}} decrypts them in the cluster with {{< g "sops" >}}SOPS{{< /g >}}. Until then, every new server created its own key for this. After every rebuild, I therefore had to read it out over SSH, enter it into GitHub, and have everything encrypted again. On my phone and under time pressure, an old value slipped through, Flux could not decrypt anything, and it rolled out not a single app.

## Approach

It was as if a hotel had to cut every room key again after each renovation and hand them out at reception by hand. First we wrote a {{< g "post-mortem" >}}postmortem{{< /g >}}, without any blame. The direct cause was the old value. The real cause was that a person had to copy a value and nobody checked whether it matched the cluster.

After that, we weighed up the options. If the key remains per server, everything has to be re-encrypted after every rebuild. But if there is a fixed key for the platform, the question is where it is stored securely. A GitHub secret is common on small platforms. But I would have had to enter it by hand once, and access to it is not logged. So I opted for AWS KMS: the key is stored sealed in the repository, only the pipeline’s apply role may unseal it, and every access is recorded in CloudTrail. The trust anchor is the {{< g "oidc" >}}OIDC{{< /g >}} connection between GitHub and AWS, which was already there.

Along the way, we noticed the next bit of manual work. The AWS bootstrap needed a temporary access key for every run, and on my phone I mixed up the ID and the secret (admittedly four times). Today it also runs via an OIDC role and starts only after my approval.

## Outcome

A rebuild is now one click on *Destroy* and one on *{{< g "terraform" >}}Terraform{{< /g >}}*. The pipeline rolls the key into the cluster via Tailscale and only turns green when Flux reports all components as ready. On the first test it was red because of a login component that no app was using any more. The new check made it visible, so we removed it.

**What I take away from this:** Every value a person copies during a deployment is a mistake waiting to happen. Secrets management with a fixed key sealed with KMS, plus a readiness check in the deployment, replaces this manual work, and a secret zero only stays where trust already exists, such as with OIDC.
