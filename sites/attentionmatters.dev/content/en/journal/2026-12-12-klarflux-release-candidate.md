---
title: "Almost done, and the next gap on the very same day"
description: "How klarflux 1.0.0-rc.1 got a budget cap for AI costs, and which bug only real-world use found."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
sourceHash: "cf784eba3d8acfa5"
machineTranslated: true
---

## Context

Real-world use finds the bugs that a test set does not. On 12 December, klarflux received version `1.0.0-rc.1`, the first release candidate, so a state we consider finished and from which only bug fixes will be added. Before that, klarflux still had to fulfil one promise from its principles: AI costs have a fixed upper limit. Until then, every step only had its own limit per run, but nothing kept an eye on the month as a whole.

## Approach

We built a budget cap of 15 euros a month. Before each run, klarflux adds up the costs for the current month, and all AI steps share what is left. Once the cap is reached, klarflux keeps collecting jobs and takes over my decisions, but no longer calls a model. At 80 per cent, the summary shows the usage.

On the very same day, the daily run lost more than half of the matches. The cause was an output limit: the answers for a batch of 20 jobs were cut off, and a cut-off answer could no longer be read at all. Now each job has twice as much space, which costs nothing extra because only written tokens are paid for. For an answer that is still cut off, klarflux keeps all complete entries, and the rest is re-evaluated in the next run.

The second gap was older. Listings from email alerts come without text and therefore never get a “matches”. klarflux now looks for the same job on the employer’s job board at Greenhouse, Ashby and Lever, via their official interfaces and entirely in code: possible job board names are derived from the employer name, and the title must match exactly once.

## Result

klarflux now has a release candidate with a clear cost cap, and a lost batch is no longer quietly counted as the day’s result. If klarflux finds an alert listing at the employer, it gets a proper assessment with text, with its own cost limit of around 1.80 euros a month.

**What I take away from this:** a monthly budget across all LLM calls with graceful degradation is more reliable than limits per step. Outputs with a fixed token limit need parsing that can make partial use of cut-off answers, and it is exactly this kind of error that only shows up when a release candidate runs in real life.
