---
title: "Almost done, and the next gap the very same day"
description: "How klarflux 1.0.0-rc.1 got a cap on AI costs, and which mistake only real-world use uncovered."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
sourceHash: "6b8a331c7f8657ef"
machineTranslated: true
---

## Context

Real-world use finds the errors that a test suite does not. On 12 December, klarflux got version `1.0.0-rc.1`, the first {{< g "release-candidate" >}}Release Candidate{{< /g >}}, in other words a state that we consider finished and from which only bug fixes are added. Before that, klarflux still had to fulfil one promise from its principles: AI costs have a fixed upper limit. Until then, every step had only its own limit per run, but nothing kept an eye on the month.

## Approach

We built a fixed monthly budget cap, like a household ledger that checks what is left in the month before every purchase. Before each run, klarflux adds up the costs for the current month, and all AI steps share the remainder. Once the cap is reached, klarflux keeps collecting jobs and takes over my decisions, but no longer calls a model. At 80 per cent, the summary shows the usage.

On the very same day, the daily run lost more than half of the matching responses. The cause was an output limit: the answers for a batch of 20 jobs were cut off, and a cut-off answer could no longer be read at all. Now each job has twice as much space, which costs nothing extra because only written tokens are paid for. If an answer is still cut off, klarflux keeps all complete entries, and the rest is reassessed in the next run.

The second gap was older. Listings from email alerts come without text and therefore never get a “fits”. klarflux now looks up the same job on the employer’s job board at Greenhouse, Ashby and Lever, via their official interfaces and entirely in code: possible job board names are derived from the employer name, and the title has to match exactly once.

## Result

klarflux now has a release candidate with a clear cost cap, and a lost batch is no longer quietly booked as the result of the day. If klarflux finds an alert listing at the employer, it gets a proper assessment with text, with its own cost limit.

**What I take away from this:** a monthly budget across all LLM calls with graceful degradation is more reliable than limits per step. Outputs with a fixed token limit need parsing that can make partial use of cut-off responses, and it is precisely this kind of error that only shows up in the real-world use of a release candidate.
