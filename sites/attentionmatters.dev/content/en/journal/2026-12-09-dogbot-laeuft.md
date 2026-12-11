---
title: "WuffChat is running on my cluster"
date: 2026-12-09
draft: false
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "dogbot", "gitops", "flux", "sops", "kubernetes"]
sourceHash: "14659f685147e1ed"
machineTranslated: true
---

Tonight at 22:35 UTC I merged a pull request that replaced a 0 with a 1 in a file.
Just over a minute later, DogBot was running on fruehlux, my first application of
my own on the cluster.

![kubectl shows the DogBot pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

## How DogBot gets onto the cluster

I did not log into the server to install anything. Flux runs on the cluster and checks
my repository every minute. What is under `apps/` there, Flux creates, and what is
missing, it removes. Starting and stopping is therefore a single line in the repository:
one instance or none.

New versions arrive the same way. DogBot builds its container image in its own
repository and has no write access on fruehlux. A scheduled job in fruehlux checks
whether there is a newer image, and then opens a pull request itself. If the CI is green,
it is merged automatically, and Flux delivers it. Every version on the cluster therefore
has an entry in Git history.

The OpenAI key is stored encrypted in the public repository. The server creates the
matching private key itself on first start, and it never leaves the cluster. I only enter
the plain text once in GitHub; a workflow encrypts it. The cluster has its own key,
separate from the one DogBot uses for development and measurement. That way I can
see the costs separately and block each one individually.

## Where the two projects stand

Since the last post, DogBot has gained an agent core, a chat interface with limits for
length and requests, and a public container image. fruehlux now has a cluster made
from code, a pipeline with security checks, and now delivery from Git. The two projects
have coordinated through a list of questions in the DogBot repository, not in chat.
Six questions, six answers by pull request, all easy to look up later.

WuffChat is not reachable from outside yet. It only runs in the cluster; I access it
through Tailscale. A public address with a certificate will follow in the next story.
Before that, the cluster key will get a spending limit, because every reply costs money,
and DogBot's own limits per user and day are only the first line of defence.

## What did not go smoothly

So that Flux would already be there on the first start, I had to rebuild the cluster
from scratch once. That was a click, but a deliberate one. While setting up the bot that
opens the pull requests, I copied the wrong key on my phone. And the scheduled job
that fetches new versions has so far never run on its own, only when I press the button.
I will look into that next.

## What I am taking away from this

The platform has grown around a real application, not around a sample app. Every
requirement from DogBot triggered a decision on fruehlux, and none was unnecessary.
Next, WuffChat will get a public address.
