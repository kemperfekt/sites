---
title: "Signing in without managing a key"
description: "How Workload Identity Federation signs GitHub Actions into Google Cloud, without a service account key as a secret."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
sourceHash: "15bd53ae2f9d480b"
machineTranslated: true
---

## Context

The safest key is the one that does not exist. klarflux reads job alerts from a folder in Google Drive and writes the results to a Google Sheet, but the daily run happens in GitHub Actions. Normally, I would store a service account key as a secret in GitHub for that, and that is exactly what I wanted to avoid.

## Approach

Instead, we set up Workload Identity Federation, a method I must admit I did not know before. Each workflow run gets a short-lived, signed token from GitHub, almost like an ID card saying: I am a run from the repository kemperfekt/klarflux. Google checks the signature and, on top of that, a condition I defined: only runs from exactly this repository are allowed in. Only then does Google issue an access token for the service account, which expires after an hour. In the workflow, that is just the line `id-token: write`, and the service account can only see the one folder and sheet I shared with it.

I set this up from my smartphone, and a few things caught on the way. Drive does not suggest service accounts when sharing, so you have to type the address in full. The folder ID has to be cut exactly from the URL, otherwise you get a 404. And the first version of our access check reported success even though Drive had rejected the request.

## Outcome

There is no key lying around that could be stolen, and therefore none that I need to protect or renew. The stumbling blocks are now in the [guide](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md), and the access check now fails when it is supposed to.

**What I take from this:** Workload Identity Federation with OIDC tokens from GitHub Actions replaces long-lived service account keys and limits access to a single repository by condition. A test that cannot fail is not a test: checking scripts need a negative case too.
