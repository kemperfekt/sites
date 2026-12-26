---
title: "An ID instead of a key"
description: "How Workload Identity Federation signs GitHub Actions into Google Cloud, without a service account key stored as a secret."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
sourceHash: "3e02f613bfa53423"
machineTranslated: true
---

## Context

The safest key is the one that does not exist. klarflux is meant to read job alerts from a folder in Google Drive and write the results into a Google Sheet, every day in GitHub Actions. Normally, you would store a service account key as a secret in GitHub, and that was exactly what I wanted to avoid. Such a key is like leaving your front door key with the neighbour: it works for anyone who gets hold of it, and keeps working until someone changes the lock.

## Approach

Instead, we set up Workload Identity Federation, a method I admittedly did not know before. Each workflow run gets a short-lived, signed token from GitHub, in effect an ID card that says: I am a run from the repository attentionmatters-dev/klarflux. Google checks the signature and, in addition, a condition I defined, namely that only runs from exactly this repository are allowed in. Only then does Google issue an access token for the service account, which expires after an hour. In the workflow, this requires the `id-token: write` permission and a login step, but no secret, and the service account only sees what I share with it.

I set this up from my phone, and a few things tripped me up along the way. Drive does not suggest service accounts when sharing, so you have to type the address in full. The folder ID has to be cut exactly from the URL, otherwise you get a 404. And the first version of our access check reported success even though Drive had rejected the request.

## Result

There is no key lying around that could be stolen, and therefore none that I need to protect or rotate. The stumbling blocks are now in the [guide](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/operations/setup-google.md), and the access check now fails when it should fail.

The ID card and the access token both expire after a short time. So if someone intercepts one of them, they only have a small window.

**What I take away from this:** Workload Identity Federation with {{< g "oidc" >}}OIDC{{< /g >}} tokens from GitHub Actions replaces long-lived service account keys and restricts access to a single repository through a condition. A test that cannot fail is not a test: check scripts need a negative case too.
