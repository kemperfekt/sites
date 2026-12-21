---
title: "WuffChat is running on my cluster"
description: "How WuffChat came to my own Kubernetes platform fruehlux via GitOps with Flux and SOPS, and where the chain still stumbled."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
sourceHash: "b2d8e169e287369b"
machineTranslated: true
---

## Context

On 9 December, WuffChat was meant to run on fruehlux for the first time, my own {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform. The split was clear: the dogbot repository builds and tests the application, and fruehlux delivers it. But that morning there was still no path for either side, and WuffChat itself still had no agent core and no chat interface.

## Approach

On the dogbot side, we built the agent core that day, along with the chat interface with limits on length and on the number of requests, and a container image. The image is built for every pull request and checked with a short smoke test, just as fruehlux will later start it, and every merge to `main` publishes a new one.

On the fruehlux side, {{< g "flux" >}}Flux{{< /g >}} is running, a {{< g "gitops" >}}GitOps{{< /g >}} tool that looks in the repository every minute and brings the cluster to the state described there. Flux works like a caretaker with a blueprint: it walks through the building regularly and puts everything where the plan says it should be, and anyone who wants to change something changes the plan. A scheduled job fetches new images and opens a pull request for that. If CI passes, it is merged automatically, and a revert is the rollback. dogbot has no write access to fruehlux. The OpenAI key is encrypted with {{< g "sops" >}}SOPS{{< /g >}}, so it can live in the public repository and only the cluster can read it.

## Result

At 23:35 I merged the pull request that sets the number of instances in one file from 0 to 1, and shortly afterwards WuffChat was running: my first application on my own platform. Since then, every version on the cluster has had an entry in Git history, and starting or stopping it is a change in one line. WuffChat was not yet reachable from outside that evening; that only came with the public address.

To be honest, the chain did not work perfectly: in the days after that, the scheduled job for new images did not run reliably by itself and had to be started manually.

![kubectl shows the DogBot pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

At one point, the caretaker image falls short: a person would ask questions if the plan looked odd. Flux implements what is on `main`, and that is why CI protects that branch in particular.

**What I take away from this:** With GitOps (Flux), every deployment becomes a commit, and a rollback is a revert. Separating build (application repository) and delivery (platform repository) via pull request keeps write access small. Secrets can be stored in the repository encrypted with SOPS, as long as only the cluster has the key.
