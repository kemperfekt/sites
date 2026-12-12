---
title: "Eight Seconds Too Early"
description: "A post-mortem on SOPS secrets in GitOps operations: why one manual step stopped all applications and how the pipeline now handles it."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
sourceHash: "62e62adb0da54b2a"
machineTranslated: true
---

On 11 December, I rebuilt my Kubernetes cluster as planned, and afterwards all websites and WuffChat were not properly reachable for around 30 minutes. Nothing broke, but the outage exposed a weak spot in our process.

## Context

Secrets such as the API key for WuffChat are stored encrypted in Git with SOPS, and only the cluster can decrypt them. Until now, each new server created its own key pair for this. I had to transfer the public part by hand: read it out over SSH, add it as a variable on GitHub, and start a workflow that re-encrypts the secrets.

That is exactly where it went wrong. The workflow ran eight seconds after I had set the variable, and was still encrypting for the old server. The new cluster could not read the secret, so Flux stopped delivering all applications, and without applications there were no certificates either. I only noticed it because of a certificate warning in the browser.

## Approach

The repair was quick because the workflow log named the key that was used, and a second run was enough. Afterwards, we wrote a post-mortem, meaning a review without assigning blame, to clarify why the process allowed the error. The answer was clear: three manual steps on a phone and under time pressure will sooner or later go wrong, and nothing checked whether the key matched the running cluster.

From that, three ADRs emerged. There is now only one fixed key for the platform, which the pipeline installs itself after every rebuild. This key is stored sealed in Git, encrypted with AWS KMS, and only the pipeline is allowed to use it. A new check no longer lets any file through that is encrypted for a different key, and the rebuild only counts as successful once Flux reports all applications as ready again.

## Result

A rebuild now consists of two workflow runs without a single copied value, and it is only green when the applications are running again. Whether this will hold up will be shown by the next rebuild. One thing still open is an alert when a delivery fails.

**What I take away from this:** Manual steps in secrets management are an operational risk, even when they are well documented. In a GitOps setup with SOPS, the pipeline should provide the key itself, check encrypted files against the active key, and use a health check of the applications as the success criterion. A blameless post-mortem makes such process gaps visible instead of only fixing the individual mistake.
