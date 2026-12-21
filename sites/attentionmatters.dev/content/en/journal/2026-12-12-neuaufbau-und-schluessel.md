---
title: "Eight seconds too early"
description: "A post-mortem on SOPS secrets in GitOps operations: why one manual step stopped every application, and how the pipeline now takes over."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
sourceHash: "d1aeecf0609dd275"
machineTranslated: true
---

On 11 December, I rebuilt my {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster as planned, and afterwards all the websites and WuffChat were not properly reachable for around 30 minutes. Nothing broke, but the outage showed a weak point in our process.

## Context

Secrets such as the WuffChat API key are stored encrypted in Git by me, with {{< g "sops" >}}SOPS{{< /g >}}, and only the cluster can decrypt them. Until now, each new server generated its own key pair for this. I had to transfer the public part by hand: read it out over SSH, add it as a variable in GitHub, and start a workflow that re-encrypted the secrets.

It is like fitting a new door lock after every move and posting the key to all your flatmates. That is exactly where things went wrong. The workflow ran eight seconds after I set the variable, and still encrypted for the old server. The new cluster could not read the secret, {{< g "flux" >}}Flux{{< /g >}} therefore stopped delivering all applications, and without applications there were no certificates either. I only noticed it because of a certificate warning in the browser.

## Approach

The repair was quick, because the workflow log named the key that was used and a second run was enough. After that, we wrote a {{< g "post-mortem" >}}Post-Mortem{{< /g >}}, a review without blame that explains why the process allowed the error. The answer was clear: three manual steps on a phone and under time pressure will go wrong sooner or later, and nothing checked whether the key matched the running cluster.

From that came three {{< g "adr" >}}ADRs{{< /g >}}. There is now only one fixed key for the platform, which the pipeline installs itself after each rebuild. This key is sealed in Git, encrypted with AWS KMS, and only the pipeline may use it. A new check no longer lets any file through that is encrypted for a different key, and the rebuild only counts as successful when Flux reports all applications ready again.

## Result

A rebuild now consists of two workflow runs without a single copied value, and it is only green when the applications are running again. Whether that holds up will show with the next rebuild. Still open is an alert if a deployment fails.

**What I take from this:** Manual steps in secrets management are an operational risk, even when they are well documented. In a {{< g "gitops" >}}GitOps{{< /g >}} setup with SOPS, the pipeline should provide the key itself, check encrypted files against the active key, and use a health check of the applications as the success criterion. A Blameless Post-Mortem makes such process gaps visible instead of only fixing the individual error.
