---
title: "Eight seconds too early"
description: "A post-mortem on SOPS secrets in GitOps operations: why one manual step stopped every application and how the pipeline will take over in future."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
sourceHash: "783d694d61ff81b9"
machineTranslated: true
---

On 11 December, I rebuilt my {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster on schedule, and after that all websites and WuffChat were not properly reachable for around 30 minutes. Nothing broke, but the outage showed up a weakness in our process.

## Context

Secrets such as WuffChat's API key are stored encrypted in Git on my side, with {{< g "sops" >}}SOPS{{< /g >}}, and only the cluster can decrypt them. So far, every new server has created its own key pair for this. I had to transfer the public part manually: read it out over SSH, add it as a variable on GitHub, and start a workflow that re-encrypts the secrets.

That is like fitting a new door lock after every move and posting the key to all the flatmates. That is exactly where things went wrong. The workflow started eight seconds after I reported the variable as set. Presumably it had not been saved yet, because it was still encrypting for the old server. The new cluster could not read the secret, so {{< g "flux" >}}Flux{{< /g >}} stopped delivering all applications, and without applications there were no certificates either. I only noticed it through a certificate warning in the browser.

## Approach

The repair was quick, because the workflow log named the key that had been used and a second run was enough. After that, we wrote a {{< g "post-mortem" >}}Post-Mortem{{< /g >}}, meaning a review without blame that clarifies why the process allowed the error. The answer was clear: three manual steps on a phone and under time pressure will go wrong sooner or later, and nothing checked whether the key matched the running cluster.

That led to three {{< g "adr" >}}ADRs{{< /g >}}. In future there will be only one fixed key for the platform, which the pipeline will install itself after every rebuild. It is to be sealed in Git, encrypted with AWS KMS, and only the pipeline may use it then. A new check will no longer let through any file that was encrypted for a different key, and the rebuild should only count as successful once Flux reports all applications as ready again.

## Result

Once the key is sealed, a rebuild consists of two workflow runs without a single copied value, and it is only green when the applications are running again. Whether that holds up will be shown by the next rebuild. One open item is still an alert if a delivery fails.

**What I take from this:** Manual steps in secrets management are an operational risk, even when they are well documented. In a {{< g "gitops" >}}GitOps{{< /g >}} setup with SOPS, the pipeline should provide the key itself, check encrypted files against the active key, and use a health check of the applications as the success criterion. A blameless post-mortem makes these process gaps visible, instead of only fixing the individual mistake.
