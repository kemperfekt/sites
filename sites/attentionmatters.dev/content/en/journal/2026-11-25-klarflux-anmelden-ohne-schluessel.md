---
title: "Sign in without a key: GitHub shows Google its ID"
date: 2026-11-25
draft: false
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit"]
sourceHash: "880f01d092aac40b"
machineTranslated: true
---

klarflux reads the job alerts from a folder in Google Drive and writes the
results to a Google Sheet. The daily run happens in GitHub Actions, though, and
it has to sign in to Google somehow for that. Normally you store a key for a service
account as a secret in GitHub. I wanted to avoid that, and it really does work
without it.

## GitHub shows Google its ID

The method is called Workload Identity Federation, and to be honest I had not come
across it like that before. Each workflow run gets a short-lived, signed token from
GitHub, something like an ID card that says: I am a run from the repository
kemperfekt/klarflux. Google checks the signature and also a condition I defined,
namely that only runs from exactly this repository are allowed in. Only then does
Google issue an access token for the service account, and that expires again after
an hour.

That means there is no key lying around somewhere that could be stolen. In the
workflow, all that is needed is the line `id-token: write`. On top of that, the
service account can only see the one folder and the sheet I shared with it, and not
my inbox.

## What tripped me up during setup

I set the whole thing up from my phone, through the consoles for Google Cloud,
Drive and Apps Script. A few things tripped me up: Drive does not suggest service
accounts when sharing, so you have to type the address in full. The folder ID has to
be cut out of the URL exactly, otherwise you get a 404. And the first version of the
access check reported success even though Drive had rejected the request. We have
included these stumbling blocks in the
[guide](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md).

## What I take away from it

What convinced me most was that the key simply does not exist, so I do not have to
worry about protecting or renewing it. And the faulty access check reminded me that a
test is only any good if it can also fail.
