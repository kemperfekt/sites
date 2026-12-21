---
title: "Eight seconds too early"
description: "A post-mortem on SOPS secrets in GitOps operations: why one manual step stopped all applications and how the pipeline now handles it."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
sourceHash: "d8c8f2dc204d0a3c"
machineTranslated: true
---

On 11 December I rebuilt my Kubernetes cluster as planned, and afterwards all websites and WuffChat were not properly reachable for around 30 minutes. Nothing was broken, but the outage exposed a weak point in our process.

## Context

Secrets such as the WuffChat API key are stored encrypted in Git on my side, with SOPS, and only the cluster can decrypt them. Until now, each new server created its own key pair for this. I had to transfer the public part by hand: read it out over SSH, add it as a variable in GitHub, and start a workflow that re-encrypted the secrets.

It is like changing the lock on your front door after every move and sending the key to all the housemates by post. That is exactly where things went wrong. The workflow ran eight seconds after I had set the variable, and still encrypted for the old server. The new cluster could not read the secret, so Flux stopped delivering all applications, and without applications there were no certificates either. I only noticed it because of a certificate warning in the browser.

## Approach

The repair was quick because the workflow log named the key it had used, and a second run was enough. Afterwards, we wrote a post-mortem, a review without any blame, to clarify why the process had allowed the error. The answer was clear: three manual steps on a mobile phone and under time pressure go wrong sooner or later, and nothing checked whether the key matched the running cluster.

From that came three ADRs. There is now only one fixed key for the platform, which the pipeline installs itself after every rebuild. This key is stored sealed in Git, encrypted with AWS KMS, and only the pipeline may use it. A new check no longer lets any file through that is encrypted for a different key, and the rebuild only counts as successful once Flux reports all applications as ready again.

## Outcome

A rebuild now consists of two workflow runs without a single copied value, and it is only green when the applications are running again. Whether that will hold up will show at the next rebuild. What is still missing is an alert when a delivery fails.

One part of the front-door image falls short: a key that arrives too late only leaves you standing outside the door. Here, it stopped the delivery of all applications at once.

**What I take away from this:** Manual steps in secrets management are an operational risk, even when they are well documented. In a GitOps setup with SOPS, the pipeline should provide the key itself, check encrypted files against the active key, and use an application health check as the success criterion. A blameless post-mortem makes these process gaps visible instead of just fixing the individual error.
