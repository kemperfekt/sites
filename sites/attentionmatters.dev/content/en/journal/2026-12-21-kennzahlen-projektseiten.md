---
title: "Which metrics belong on a project page?"
description: "How we separated public and internal metrics: outcome KPIs such as availability, Lead Time for Changes with DORA levels, and response quality on the website; everything else stays in internal monitoring."
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
sourceHash: "78b5622859b3ac4b"
machineTranslated: true
---

## Context

Since monitoring has been running, there are dozens of metrics for each project: memory, response times, deployments, error rates, costs. The question was which of them belong on the project pages. If you show all of them, nobody can make sense of them any more, and if you show the wrong ones, they describe technology rather than impact.

Cars have solved the same problem for decades. On the dashboard you see speed, fuel level and a warning light; that is all you need for driving. The many hundreds of values from the control unit are read out by the garage with its diagnostic tool.

## Approach

For each project, I decided what belongs on the dashboard. The rule for this was: a few outcome KPIs, that is, numbers that show what reaches the user, each with a target or comparison value.

For fruehlux, these are availability over 30 days and Lead Time for Changes, that is, the time from a change in the code until it goes live. We classify this number according to the stages of the DORA report, an annual study of software team performance. For WuffChat, it is the response quality from the weekly {{< g "evaluation" >}}evaluation{{< /g >}}, plus three checks: Balu stays in character, gives no risky advice, and the AI notice is visible. Deployment frequency, error rate, recovery time, utilisation and costs stay in the garage, that is, in internal monitoring.

It was also important to us how the numbers get onto the website. A workflow reads a fixed list of values from monitoring once a day and writes them to the website repository as a file via pull request. The site is then static; there is no script and no connection from the website into monitoring. So when someone visits the site, they see numbers, not an interface.

## Result

Each project page now has the *Performance* and *Architecture* tabs. Under *Performance* are status, metrics and quality goals; under *Architecture* are the building blocks, the most important decisions and security measures, each linked to {{< g "adr" >}}ADRs{{< /g >}} or documents. On halokline, the content is still to follow. For fruehlux, the first run against the real history came out at an average of around 79 minutes from change to live: according to DORA, that is the Elite level.

Our numbers arrive once a day. That is enough for a project page, because anyone reading it wants to see the trend, not the last second.

**What I take from this:** Public metrics are outcome KPIs with a target and benchmark, such as DORA levels, and not everything that monitoring provides. A daily static export with an allowlist of values shows them without making monitoring reachable from the outside.
