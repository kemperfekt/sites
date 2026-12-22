---
title: "Almost done, and the next gap the very same day"
description: "How klarflux 1.0.0-rc.1 got a budget cap for AI costs, and which bug only real-world use uncovered."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
sourceHash: "05680c7c2b160d96"
machineTranslated: true
---

## Context

Real-world use finds the bugs that a test set does not. On 12 December, klarflux got version `1.0.0-rc.1`, the first {{< g "release-candidate" >}}Release Candidate{{< /g >}}, in other words a state we consider finished enough to check in real use. Before that, klarflux still had to fulfil a promise from its principles: AI costs have a fixed upper limit. Until then, each step only had its own limit per run. The month was limited only by the provider’s limit; klarflux itself knew nothing about it.

## Approach

We built a fixed budget cap per month, like a household account that checks before every purchase what is still left for the month. Before each run, klarflux adds up the costs for the current month, and all AI steps share what is left. If the cap is reached, klarflux keeps collecting jobs and applies my decisions, but no longer calls a model. From 80 per cent onwards, the summary shows the usage.

On the morning of the same day, the daily run had lost more than half of the role fit answers. The cause was an output limit: the answers for a batch of 20 jobs were cut off, and a cut-off answer could no longer be read at all. Now each job has twice as much room, which costs nothing extra, because only written tokens are paid for. If an answer is still cut off, klarflux keeps all the complete entries, and the rest is reassessed in the next run.

The second gap was older. Listings from email alerts come without text and therefore never get a “fits”. A new step is meant to look up the same job on the employer’s job board at Greenhouse, Ashby and Lever, via their official interfaces and entirely in code: the employer name is used to generate possible names of the job board, and the title has to match exactly once.

## Outcome

klarflux now has a release candidate with a clear cost cap, and a lost batch is no longer counted as the result of the day. If the new step finds an alert listing on the employer’s site, it is to get a proper assessment with text, with its own cost limit. How often that succeeds, the next runs will have to show.

**What I take from this:** a monthly budget across all LLM calls in operation, with graceful degradation, is more reliable than limits per step. Outputs with a fixed token limit need parsing that can make partial use of cut-off answers, and it is often only real-world use that shows exactly such bugs.
