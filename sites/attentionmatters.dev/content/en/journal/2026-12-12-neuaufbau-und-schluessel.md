---
title: "Eight Seconds Too Early"
description: "A post-mortem on SOPS secrets in GitOps operations: why one manual step stopped every application and how the pipeline now takes over."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
sourceHash: "051ea5dcd3ad3d2d"
machineTranslated: true
---

On 11 December, I rebuilt my {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster on schedule, and after that all websites and WuffChat were not properly reachable for about 30 minutes. Nothing broke, but the outage revealed a weak point in our process.

## Context

Secrets such as the WuffChat API key are stored encrypted in Git for me, with {{< g "sops" >}}SOPS{{< /g >}}, and only the cluster can decrypt them. Until now, every new server created its own key pair for this. I had to transfer the public part by hand: read it out over SSH, add it as a variable on GitHub, and start a workflow that re-encrypted the secrets.

It is like fitting a new door lock after every move and posting the key to all the flatmates. That is exactly where things went wrong. The workflow ran eight seconds after I had set the variable, and still encrypted for the old server. The new cluster could not read the secret, so {{< g "flux" >}}Flux{{< /g >}} stopped delivering all applications, and without applications there were no certificates either. I only noticed it when a certificate warning appeared in the browser.

## Approach

The fix was quick because the workflow log named the key it had used, and a second run was enough. After that, we wrote a {{< g "post-mortem" >}}Post-Mortem{{< /g >}}, a blameless review that clarifies why the process allowed the error. The answer was clear: three manual steps on a mobile phone and under time pressure will sooner or later go wrong, and nothing checked whether the key matched the running cluster.

That became three {{< g "adr" >}}ADRs{{< /g >}}. There is now only one fixed key for the platform, which the pipeline installs itself after every rebuild. This key is sealed in Git, encrypted with AWS KMS, and only the pipeline may use it. A new check no longer lets any file through that is encrypted for a different key, and the rebuild only counts as successful once Flux reports all applications ready again.

## Result

A rebuild now consists of two workflow runs without a single copied value, and it is only green when the applications are running again. Whether this will hold up will show at the next rebuild. One thing still missing is an alert when a delivery fails.

One part of the door-lock picture is not quite right: a key that arrives too late only leaves you standing outside the door. Here, it stopped the delivery of all applications at once.

**What I take away from this:** manual steps in secrets management are an operational risk, even when they are well documented. In a {{< g "gitops" >}}GitOps{{< /g >}} setup with SOPS, the pipeline should provide the key itself, check encrypted files against the active key, and use a health check of the applications as the success criterion. A blameless post-mortem makes these process gaps visible instead of only fixing the individual error.
