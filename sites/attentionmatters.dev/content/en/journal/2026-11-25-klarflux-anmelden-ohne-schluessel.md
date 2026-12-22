---
title: "An ID instead of a key"
description: "How Workload Identity Federation signs GitHub Actions into Google Cloud, without a service account key as a secret."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
sourceHash: "a416537adf1c29fd"
machineTranslated: true
---

## Context

The safest key is the one that does not exist. klarflux reads job alerts from a folder in Google Drive and writes the results to a Google Sheet, but the daily run happens in GitHub Actions. Normally, you would store a key for a service account as a secret in GitHub, and that was exactly what I wanted to avoid. Such a key is like a master key left under the doormat: it works for anyone who finds it, and it keeps working until someone changes the lock.

## Approach

Instead, we set up Workload Identity Federation, a process I admittedly did not know beforehand. Each workflow run receives a short-lived, signed token from GitHub, in a sense an ID with the note: I am a run from the repository kemperfekt/klarflux. Google checks the signature and also a condition I defined, namely that only runs from exactly this repository may get through. Only then does Google issue an access token for the service account, which expires after an hour. In the workflow, that only needs the line `id-token: write`, and the service account can only see the one folder and the sheet I shared with it.

I set it up from my smartphone, and a few things snagged along the way. Drive does not suggest service accounts when sharing, so you have to type the address in full. The folder ID has to be cut exactly out of the URL, otherwise you get a 404. And the first version of our access check reported success even though Drive had rejected the request.

## Outcome

There is no key lying around that could be stolen, and therefore none that I need to protect or renew. The stumbling blocks are now in the [guide](https://github.com/kemperfekt/klarflux/blob/main/docs/operations/setup-google.md), and the access check now fails when it is supposed to fail.

The ID is only valid for a single run, so if someone intercepts it, there is not much they can do with it.

**What I take away from this:** Workload Identity Federation with {{< g "oidc" >}}OIDC{{< /g >}} tokens from GitHub Actions replaces long-lived service account keys and restricts access to a single repository by condition. A test that cannot fail is not a test: checking scripts need a negative case too.
