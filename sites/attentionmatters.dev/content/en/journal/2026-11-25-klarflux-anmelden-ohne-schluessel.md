---
title: "An ID instead of a key"
description: "How Workload Identity Federation signs GitHub Actions in to Google Cloud, without a service account key as a secret."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
sourceHash: "795637d4db93de3a"
machineTranslated: true
---

## Context

The safest key is the one that does not exist. klarflux reads job alerts from a folder in Google Drive and writes the results to a Google Sheet, but the daily run happens in GitHub Actions. Normally, you would store a service account key as a secret in GitHub, and that was exactly what I wanted to avoid. Such a key is like a master key left under the doormat: it works for anyone who finds it, and keeps working until someone changes the lock.

## Approach

Instead, we set up Workload Identity Federation, a method I honestly did not know before. Each workflow run gets a short-lived, signed token from GitHub, rather like an ID card with the note: I am a run from the repository kemperfekt/klarflux. Google checks the signature and also a condition I defined, namely that only runs from exactly this repository are allowed in. Only then does Google issue an access token for the service account, which expires after an hour. In the workflow, all that is needed is the line `id-token: write`, and the service account can only see the one folder and sheet I shared with it.

I set it up from my smartphone, and a few things caught on the way. Drive does not suggest service accounts when sharing, so you have to type the address in full. The folder ID has to be cut exactly from the URL, otherwise you get a 404. And the first version of our access check reported success even though Drive had rejected the request.

## Result

There is no key lying around somewhere that could be stolen, and therefore none that I need to protect or renew. The stumbling blocks are now in the [guide](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md), and the access check now fails when it is supposed to fail.

In one respect, the ID comparison falls short: a real ID is valid for years, this one only for a single run. That is exactly where its strength lies, because anyone who intercepts it can do little with it.

**What I take from this:** Workload Identity Federation with OIDC tokens from GitHub Actions replaces long-lived service account keys and restricts access by condition to a single repository. A test that cannot fail is not a test: check scripts need a negative case too.
