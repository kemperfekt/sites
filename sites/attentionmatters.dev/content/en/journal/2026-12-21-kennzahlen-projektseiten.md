---
title: "Which metrics belong on a project page?"
description: "How we separated public and internal metrics: outcome KPIs such as availability, lead time for changes with DORA stages, and response quality on the website; everything else stays in internal monitoring."
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
sourceHash: "c9cb8b586211015b"
machineTranslated: true
---

## Context

Since the monitoring has been running, each project has had dozens of measurements: memory, response times, deployments, error rates, costs. The question was which of these belong on the project pages. If you show everything, no one can make sense of it any more; if you show the wrong things, they describe technology rather than impact.

Cars have solved the same problem for decades. On the dashboard you see speed, fuel level and a warning light; that is all you need to drive. The hundreds of values from the control unit are read by the garage with its diagnostic tool.

## Approach

For each project, I decided what should go on the dashboard. The rule for that was: a few outcome KPIs, meaning numbers that show what reaches the user, each with a target or comparison value.

For fruehlux, these are availability over 30 days and lead time for changes, meaning the time from a change in the code until it is live. We classify this figure according to the stages of the DORA report, an annual study of software team performance. For WuffChat, it is the response quality from the weekly evaluation, plus three checks: Balu stays in character, gives no risky advice, and the AI notice is visible. Deployment frequency, error rate, recovery time, utilisation and costs stay in the garage, that is, in internal monitoring.

It was also important to us how the numbers get onto the website. A workflow reads a fixed list of values from the monitoring once a day and saves them as a file in the website repository via a pull request. The page is then static; there is no script and no connection from the website to the monitoring. So anyone who visits the page sees numbers, not an interface.

## Result

Each project page now has the *Performance* and *Architecture* tabs. Under *Performance* are status, metrics and quality goals; under *Architecture* are the building blocks, the key decisions and security measures, each linked to its ADRs. For fruehlux, the first run against the real history produced 27 deployments in 30 days, averaging around 79 minutes from change to live: Elite by DORA.

There is one place where the dashboard image falls short: the speedometer shows the moment, while our numbers arrive once a day. For a project page, that is enough, because anyone reading it wants to see the trend, not the last second.

What I take from this is: public metrics are outcome KPIs with a target and benchmark, such as DORA stages, not everything the monitoring provides. A daily static export with an allowlist of values shows them without making the monitoring reachable from outside.
