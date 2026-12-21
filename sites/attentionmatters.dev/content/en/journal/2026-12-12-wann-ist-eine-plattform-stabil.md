---
title: "When is a platform stable?"
description: "How ADR-0029 sets verifiable criteria for fruehlux for a release candidate, with a Production Readiness Review and a 99 per cent SLO."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "94adbd6d7a7f14c1"
machineTranslated: true
---

## Context

“Stable” is a feeling until someone writes down what it means. On fruehlux, my websites and WuffChat now run, so the applications are further along than the operation beneath them. Of the nine MVP stories, six were done; monitoring, {{< g "runbook" >}}runbook{{< /g >}} and an emergency drill were still open. But my aim goes beyond the MVP: the platform should run without daily care and recover itself to the desired state after disruptions.

## Approach

We first looked at how the industry handles this. A {{< g "release-candidate" >}}release candidate{{< /g >}} is a version that is considered ready to ship, and from then on only bug fixes are added. In operations, there is the Production Readiness Review, a checklist covering monitoring, alerts, runbooks, recovery and security.

Three routes were on the table: simply calling the current state stable, a release candidate with criteria and a probation period, or first building a complete enterprise base with signed images and a second environment. The first route was ruled out because the outage on 11 December was noticed in the browser, not by an alert. The third would have cost around four days and more storage on a server with 4 GB. So the middle route won.

In house building, this is the inspection before handover: a list of points is ticked off, and after that the warranty period begins, during which it becomes clear whether the house holds up. The criteria in ADR-0029 cover three areas. In terms of usage, each website responds with a valid certificate, and a new version reaches the cluster within 30 minutes without manual intervention. In operations, I learn of an outage within 15 minutes on my phone, a rebuild brings all sites back within an hour, and every alert has a runbook that has been tested in an exercise with a deliberate fault. A Service Level Objective of 99 per cent availability per month, measured from the outside, applies. That is a little over seven hours of downtime, which sounds generous, but with a single server it would not be serious to promise more.

## Result

If all criteria are met, a pull request checks them off with evidence, and my merge is the acceptance. The state then gets the version `v1.0.0-rc.1`, and if the platform remains free of blocking incidents for 14 days, that exact state becomes `v1.0.0`. fruehlux’s roadmap therefore has a clear end, and the next things on the list are monitoring and the emergency drill.

**What I take from this:** release criteria in the style of a Production Readiness Review turn “stable” into a testable statement. An SLO has to fit the architecture, and a probation period for the release candidate shows whether the criteria hold up in operation.
