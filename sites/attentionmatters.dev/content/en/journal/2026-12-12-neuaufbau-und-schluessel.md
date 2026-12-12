---
title: "A planned rebuild and 30 minutes without a certificate"
date: 2026-12-12
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
sourceHash: "45ffa1b53b4479a2"
machineTranslated: true
---

On 11 December, I rebuilt my cluster as planned, and after that all the websites and WuffChat were not properly reachable for around 30 minutes. Nothing broke permanently, but the error showed a weak point in the process, which we fixed in principle the next day.

## Context

The rebuild was necessary because the cluster should only keep logs for up to 14 days (ADR-0021), and this setting only takes effect on a new server. Secrets such as WuffChat’s API key are stored by me encrypted in Git, with SOPS, and only the cluster can decrypt them. Under the previous design, every new server created a new key pair for this, and I had to transfer the public part by hand: read it out over SSH, enter it into a variable in GitHub, and start a workflow that re-encrypts the secrets.

That was exactly where things went wrong. The workflow ran eight seconds after I reported the variable as set, and was still encrypting for the old server’s key. The new cluster could not read the secret, Flux stopped delivering all applications, and without applications there were no certificates either. I noticed it in the browser, from a certificate warning on attentionmatters.dev.

## Approach

It was fixed quickly: the workflow log named the key that had been used, the cause was clear after a few minutes, and a second run repaired it without me having to change anything on the cluster by hand. Afterwards, we wrote a post-mortem, a review without blame, focused on why the process allowed the error rather than who made it. The answer was quite clear: three manual steps, on a phone and under time pressure, will sooner or later carry the wrong value, and nothing checked whether the key matched the running cluster.

Three ADRs came out of that. With ADR-0028 there is now only one fixed key for the platform, which the pipeline installs itself after every rebuild. The rebuild only counts as successful once Flux then reports all applications ready again, and a new check no longer lets any encrypted file through that was encrypted for a different key. With ADR-0030, that key itself is stored sealed in Git, encrypted with AWS KMS, a key service where every access is logged and which only the build pipeline may use. That means I no longer have to copy a key by hand even the first time. And with ADR-0031, the setup of the AWS basics also signs in without a stored access key, using GitHub’s short-lived login, which the other pipelines already use. Because this role has very broad permissions, each run waits for my explicit approval by click.

## Result

A rebuild is now two workflow runs, without a single copied value, and it only goes green when the applications are running again. A failure like the one on 11 December will no longer be noticed by me in the browser, but prevented by the pipeline. The next rebuild will show whether this holds up. Still open from the post-mortem are an alert for when a delivery fails, and the question of whether websites without secrets should be separated from the other applications, so that a single secret can no longer block them.
