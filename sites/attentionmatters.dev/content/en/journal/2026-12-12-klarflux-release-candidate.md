---
title: "Almost done, and the next gap on the same day"
description: "How klarflux 1.0.0-rc.1 got a budget cap for AI costs, and which bug only real-world use found."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
sourceHash: "2769f84f566695f7"
machineTranslated: true
---

## Context

Real-world use finds the bugs that a test set does not. On 12 December, klarflux got version `1.0.0-rc.1`, the first {{< g "release-candidate" >}}Release Candidate{{< /g >}}, in other words a state we consider finished and from which only bug fixes are added. Before that, klarflux still had to fulfil a promise from its principles: AI costs have a fixed upper limit. Until then, each step had only its own limit per run, but nothing kept an eye on the month as a whole.

## Approach

We built a fixed monthly budget cap, like a household budget that checks what is left in the month before every purchase. Before each run, klarflux totals up the costs for the current month, and all AI steps share what is left. Once the cap is reached, klarflux keeps collecting jobs and takes over my decisions, but no longer calls a model. At 80 per cent, the summary shows the usage.

Still on the same day, the daily run lost more than half of the match responses. The cause was an output limit: the responses for a batch of 20 jobs were cut off, and a cut-off response could no longer be read at all. Now each job has twice as much room, which does not cost anything extra, because only written tokens are paid for. If a response is still cut off, klarflux keeps all complete entries, and the rest is reassessed in the next run.

The second gap was older. Alerts from email notifications come without text and therefore never get a “fits”. klarflux now looks up the same job on the employer’s job board at Greenhouse, Ashby, and Lever, via their official interfaces and purely in code: possible job board names are formed from the employer name, and the title has to match exactly once.

## Result

klarflux now has a release candidate with a clear cost cap, and a lost batch is no longer quietly counted as the day’s result. If klarflux finds an alert listing at the employer, it gets a real assessment with text, with its own cost limit.

One part of the household-budget image still falls short: when the money is gone there, the shopping stops. klarflux keeps collecting and catches up with the assessment as soon as the new month begins.

**What I take from this:** A monthly budget across all LLM calls with graceful degradation is more reliable than limits per step. Outputs with a fixed token limit need parsing that can make partial use of cut-off responses, and it is exactly this kind of error that only real operation of a release candidate reveals.
