---
title: "Which metrics belong on a project page?"
description: "How we separated public and internal metrics: outcome KPIs such as availability, Lead Time for Changes with DORA level, and answer quality on the website; everything else stays in internal monitoring."
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
sourceHash: "abe77372e1643702"
machineTranslated: true
---

## Context

Since the monitoring has been running, each project has dozens of measurements: memory, response times, deployments, error rates, costs. The question was which of these belong on the project pages. If you show all of them, nobody can make sense of anything any more; and if you show the wrong ones, they describe technology rather than impact.

Cars have solved the same problem for decades. On the dashboard there is speed, fuel level, and a warning light; that is all you need to drive. The hundreds of values from the control unit are read out by the workshop with its diagnostic device.

## Approach

For each project, I decided what belongs on the dashboard. The rule was: a few outcome KPIs, meaning numbers that show what reaches the user, each with a target or benchmark.

For fruehlux, these are availability over 30 days and Lead Time for Changes, that is, the time from a change in the code until it goes live. We classify this number according to the levels of the DORA report, an annual study of software team performance. For WuffChat, it is the answer quality from the weekly {{< g "evaluation" >}}evaluation{{< /g >}}, plus three checks: Balu stays in character, gives no risky advice, and the AI notice is visible. Deployment frequency, error rate, recovery time, utilisation, and costs stay in the workshop, that is, in internal monitoring.

It was also important to us how the numbers get onto the website. A workflow reads a fixed list of values from the monitoring once a day and uses a pull request to place them as a file in the website repository. The page is then static; there is no script and no connection from the website into the monitoring. So anyone visiting the page sees numbers, not an interface.

## Result

Each project page now has the *Performance* and *Architecture* tabs. Under *Performance* there are status, metrics, and quality goals; under *Architecture* there are the building blocks, the key decisions, and security measures, each linked to their {{< g "adr" >}}ADRs{{< /g >}}. For fruehlux, the first run against the real history gave 27 deployments in 30 days, averaging about 79 minutes from change to live: by DORA, that is Elite.

Our numbers come once a day. That is enough for a project page, because anyone reading it wants to see the trend, not the last second.

What I take from this is: public metrics are outcome KPIs with a target and benchmark, such as DORA levels, not everything the monitoring produces. A daily static export with an allowlist of values shows them without making the monitoring accessible from the outside.
