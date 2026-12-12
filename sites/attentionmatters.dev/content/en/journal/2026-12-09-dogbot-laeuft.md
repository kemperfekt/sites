---
title: "WuffChat runs on my cluster"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
sourceHash: "79cfee0f5b09b4be"
machineTranslated: true
---

## Context

Since the change of course on 8 December, WuffChat was meant to run on fruehlux, my
own Kubernetes platform. The split was clear: the dogbot repository builds
and tests the application, fruehlux delivers it. On the morning of 9 December,
though, there was still no path on either side, and WuffChat itself still had no
agent core and no chat interface.

## Approach

On the dogbot side, that day brought the agent core, the chat interface with limits
on length and on the number of requests, and a container image that is built for each
pull request and checked with a short smoke test, just as fruehlux later starts it.
Every merge to `main` publishes a new image.

On the fruehlux side, Flux runs, a GitOps tool that looks in the repository every
minute and brings the cluster to the state described there. A scheduled job fetches
new images and opens its own pull request for that. When CI is green, it is
automatically merged, and a revert is the rollback. dogbot has no write access to
fruehlux. SOPS encrypts the OpenAI key, so it can live in the public repository and
only the cluster can read it. The cluster has its own key with its own spending
limit, separate from the one for development and measurement. We did not resolve
open questions between the projects in chat, but as questions and answers via pull
request in the dogbot repository.

## Result

At 23:35 I merged the pull request that sets the number of instances from 0 to 1 in
one file, and shortly afterwards WuffChat was running on fruehlux, my first
application of my own on my own platform. Since then, every version on the cluster
has had an entry in the Git history, and starting or stopping is a change in a single
line. WuffChat was not yet reachable from outside that evening; that only came later
with the public address. One weakness showed up in the days after that: the scheduled
job for new images did not run reliably on its own and had to be started by hand.

![kubectl shows the DogBot pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)
