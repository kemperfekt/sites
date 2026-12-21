---
title: "An ID card instead of a key"
description: "How Workload Identity Federation signs GitHub Actions into Google Cloud, without a service account key as a secret."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
sourceHash: "9987366f6a5fe16d"
machineTranslated: true
---

## Context

The safest key is the one that does not exist. klarflux reads job alerts from a folder in Google Drive and writes the results to a Google Sheet, but the daily run happens in GitHub Actions. Normally, you would store a key for a service account in GitHub as a secret, and that was exactly what I wanted to avoid. Such a key is like a master key left under the doormat: it works for anyone who finds it, and it keeps working until someone changes the lock.

## Approach

Instead, we set up Workload Identity Federation, a method I must admit I did not know beforehand. Each workflow run gets a short-lived, signed token from GitHub, in effect an ID card with the note: I am a run from the repository kemperfekt/klarflux. Google checks the signature and also a condition I defined, namely that only runs from exactly this repository are allowed in. Only then does Google issue an access token for the service account, which expires after an hour. In the workflow, that is just the line `id-token: write`, and the service account can only see the one folder and the sheet I shared with it.

I set this up from my smartphone, and a few things went wrong along the way. Drive does not suggest service accounts when you share something, so you have to type the address in full. The folder ID has to be cut exactly from the URL, otherwise you get a 404. And the first version of our access check reported success even though Drive had rejected the request.

## Result

There is no key lying around somewhere that could be stolen, and therefore none that I need to protect or replace. The stumbling blocks are now in the [guide](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md), and the access check now fails when it should fail.

In one respect, the ID card comparison falls short: a real ID card is valid for years, this one only for a single run. That is precisely what makes it strong, because if someone intercepts it, they can do little with it.

**What I take away from this:** Workload Identity Federation with {{< g "oidc" >}}OIDC{{< /g >}} tokens from GitHub Actions replaces long-lived service account keys and limits access to a single repository through a condition. A test that cannot fail is not a test: check scripts need a negative case too.
