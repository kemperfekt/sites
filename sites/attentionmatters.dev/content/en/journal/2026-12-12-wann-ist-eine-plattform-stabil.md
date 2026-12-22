---
title: "When is a platform stable?"
description: "How ADR-0029 sets testable criteria for a release candidate for fruehlux, with a Production Readiness Review and an SLO of 99 per cent."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "bb9c41ee23e88348"
machineTranslated: true
---

## Context

“Stable” is a feeling as long as no one writes down what it means. On fruehlux, my websites and WuffChat are now running, so the applications are further along than the operations beneath them. Of the nine MVP stories, six were finished and the seventh was almost done; what was still open were monitoring, {{< g "runbook" >}}runbook{{< /g >}} and an emergency drill. But my goal goes beyond the MVP: the platform should run without daily care and recover itself to the desired state after disruptions.

## Approach

We first looked at how the industry handles this. A {{< g "release-candidate" >}}release candidate{{< /g >}} is a version that is considered fit for delivery, and from that point on only bug fixes are added. In operations, there is the Production Readiness Review, a checklist covering monitoring, alerts, runbooks, recovery and security.

Three paths were up for discussion: simply call the current state stable, define a release candidate with criteria and a probation period, or first build a complete enterprise base with signed images and a second environment. The first path was ruled out because the outage on 11 December was noticed in the browser, not by an alert. The third would have cost around four days and more memory on a server with 4 GB. So we went with the middle path.

In house building, this is the final inspection: a list of points is ticked off, and then the warranty period begins, during which it becomes clear whether the house holds up. The criteria in ADR-0029 cover usage, operations, security and costs. For usage, every website must respond with a valid certificate, and a new version must reach the cluster within 30 minutes without any manual step. In operations, I am informed of an outage within 15 minutes on my phone, a rebuild brings all sites back within an hour, every alert has a runbook, and a drill with a deliberately introduced fault has been completed. The Service Level Objective is 99 per cent availability per month, measured from the outside. That works out at a little over seven hours of downtime, which sounds generous, but with a single server promising more would not be credible.

## Result

If all criteria are met, a pull request ticks them off with evidence, and my merge is the acceptance. The state then gets the version `v1.0.0-rc.1`, and if the platform remains free of a blocking incident for 14 days, that exact state becomes `v1.0.0`. The fruehlux roadmap therefore has a clear end, and the next things on the list are monitoring and the emergency drill.

**What I take from this:** release criteria in the style of a Production Readiness Review turn “stable” into a testable statement. An SLO has to match the architecture, and a probation period for the release candidate shows whether the criteria hold up in operations.
