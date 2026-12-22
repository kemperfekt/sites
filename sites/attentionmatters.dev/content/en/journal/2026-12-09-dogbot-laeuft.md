---
title: "WuffChat runs on my cluster"
description: "How WuffChat came onto its own Kubernetes platform fruehlux via GitOps with Flux and SOPS, and where the chain still caught."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
sourceHash: "08e3dc9e4e8c6b20"
machineTranslated: true
---

## Context

On 9 December, WuffChat was meant to run on fruehlux for the first time, my own {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform. The split was clear: the dogbot repository builds and tests the application, and fruehlux delivers it. But that morning there was still no path on either side, and WuffChat itself still had neither an agent core nor a chat interface.

## Approach

On the dogbot side, that day we built the agent core, along with the chat interface with limits on length and on the number of requests, and a container image. The image is built with every pull request and checked with a short smoke test, just as fruehlux later starts it, and every merge to `main` publishes a new one.

On the fruehlux side, {{< g "flux" >}}Flux{{< /g >}} runs, a {{< g "gitops" >}}GitOps{{< /g >}} tool that looks in the repository every minute and brings the cluster to the state described there. Flux works like a caretaker with a building plan: he goes through the house regularly and puts everything where the plan says it should be, and anyone who wants to change something changes the plan. Flux implements what is on `main`, without asking, and that is why the CI protects exactly this branch. A scheduled job fetches new images and opens a pull request for them itself. If the CI is green, it is merged automatically, and a revert is the rollback. dogbot has no write access to fruehlux. The OpenAI key is encrypted by {{< g "sops" >}}SOPS{{< /g >}}, so it can live in the public repository and only the cluster can read it.

## Result

At 23:35 I merged the pull request that changes the number of instances in one file from 0 to 1, and shortly afterwards WuffChat was running: my first application of my own on my own platform. Since then, every version on the cluster has had an entry in Git history, and starting or stopping it is a change in one line. WuffChat is not yet reachable from outside, as the public address is still missing.

To be honest, the chain was not quite smooth: the scheduled job for new images has not yet run on its own.

![kubectl shows the DogBot pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

**What I take away from this:** With GitOps (Flux), every deployment becomes a commit, and a rollback is a revert. Separating build (application repository) and delivery (platform repository) via pull request keeps write access small. Secrets can be stored in the repository encrypted with SOPS, as long as only the cluster has the key.
