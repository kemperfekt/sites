---
title: "Which metrics belong on a project page?"
description: "How we separated public and internal metrics: outcome KPIs such as availability, Lead Time for Changes with DORA level, and response quality on the website; everything else stays in internal monitoring."
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
sourceHash: "7ea596205e0f4eee"
machineTranslated: true
---

## Context

Since monitoring has been running, each project has had dozens of metrics: memory, response times, deployments, error rates, costs. The question was which of these belong on the project pages. If you show everything, no one can make sense of it any more; if you show the wrong things, they describe technology rather than impact.

Cars have solved the same problem for decades. On the dashboard you see speed, fuel level and a warning light; that is all you need to drive. The hundreds of values from the control unit are read out by the workshop with its diagnostic tool.

## Approach

For each project, I decided what belongs on the dashboard. The rule for this: a few outcome KPIs, meaning numbers that show what reaches the user, each with a target or comparison value.

For fruehlux, these are availability over 30 days and Lead Time for Changes, meaning the time from a change in the code until it is live. We classify this number according to the levels in the DORA report, an annual study on the performance of software teams. For WuffChat, it is the response quality from the weekly {{< g "evaluation" >}}evaluation{{< /g >}}, plus three checks: Balu stays in character, gives no risky advice, and the AI notice is visible. Deployment frequency, error rate, recovery time, utilisation and costs stay in the workshop, in other words in internal monitoring.

It was also important to us how the numbers reach the website. A workflow reads a fixed list of values from monitoring once a day and stores them as a file in the website repository via a Pull Request. The site is then static; there is no script and no connection from the website to monitoring. So when someone visits the site, they see numbers and no interface.

## Result

Each project page now has the *Performance* and *Architecture* tabs. Under *Performance* you will find status, metrics and quality goals; under *Architecture* you will find the building blocks, the key decisions and security measures, each linked to its {{< g "adr" >}}ADRs{{< /g >}}. For fruehlux, the first run against the real history produced 27 deployments in 30 days, averaging around 79 minutes from change to live: DORA Elite.

There is one place where the dashboard comparison falls short: the speedometer shows the moment, whereas our figures come in once a day. For a project page, that is enough, because whoever reads it wants to see the trend, not the last second.

What I take from this: public metrics are outcome KPIs with targets and benchmarks, such as DORA levels, and not everything that monitoring provides. A daily static export with an allowlist of values shows them without making monitoring accessible from the outside.
