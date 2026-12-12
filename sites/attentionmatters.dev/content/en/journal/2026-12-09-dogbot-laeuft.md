---
title: "WuffChat is running on my cluster"
description: "How WuffChat came onto my own Kubernetes platform, fruehlux, via GitOps with Flux and SOPS, and where the chain still snagged."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
sourceHash: "ece9e7d43b8df858"
machineTranslated: true
---

## Context

On 9 December, WuffChat was due to run on fruehlux for the first time, my own Kubernetes platform. The split was clear: the dogbot repository builds and tests the application, fruehlux delivers it. But that morning there was still no path on either side, and WuffChat itself still had neither an agent core nor a chat interface.

## Approach

On the dogbot side, we built the agent core that day, along with the chat interface with limits on length and number of requests, and a container image. The image is built for every pull request and checked with a short smoke test, just as fruehlux starts it later, and every merge to `main` publishes a new one.

On the fruehlux side, Flux runs there, a GitOps tool that checks the repository every minute and brings the cluster to the state described there. New images are fetched by a scheduled job that opens a pull request for that purpose itself. If CI passes, it is merged automatically, and a revert is the rollback. dogbot has no write access to fruehlux. The OpenAI key is encrypted with SOPS, so it can live in the public repository and only the cluster can read it.

## Outcome

At 23:35 I merged the pull request that changes the number of instances in one file from 0 to 1, and shortly after that WuffChat was running: my first application of my own on my own platform. Since then, every version on the cluster has had an entry in Git history, and starting or stopping it is a change in a single line. WuffChat was not yet reachable from outside that evening; that only came with the public address.

Admittedly, the chain did not run perfectly: in the days after that, the scheduled job for new images did not run reliably on its own and had to be triggered by hand.

![kubectl shows the DogBot pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

**What I take from this:** With GitOps (Flux), every deployment becomes a commit, and a rollback is a revert. Separating build (application repository) and delivery (platform repository) via pull request keeps write access small. Secrets can be stored in the repository encrypted with SOPS, as long as only the cluster has the key.
