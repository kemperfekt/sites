---
title: "When is a platform stable?"
description: "How ADR-0029 defines verifiable criteria for a Release Candidate for fruehlux, with a Production Readiness Review and a 99 per cent SLO."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "c29041856abd234d"
machineTranslated: true
---

## Context

“Stable” is a feeling, as long as no one writes down what it means. On fruehlux, my websites and WuffChat now run there, so the applications are further along than the operation underneath them. Of nine MVP stories, six were done; the remaining ones were monitoring, a runbook and an emergency drill. But my goal goes beyond the MVP: the platform should run without daily upkeep and restore itself to the intended state after disruptions.

## Approach

First we looked at how the industry handles this. A Release Candidate is a version that is considered fit for delivery, and from that point on only bug fixes are added. In operations, the equivalent is the Production Readiness Review, a checklist covering monitoring, alerts, runbooks, recovery and security.

Three paths were up for discussion: simply call the current state stable, define a Release Candidate with criteria and a probation period, or first build a complete enterprise baseline with signed images and a second environment. The first path was ruled out because the outage on 11 December was noticed in the browser, not through an alert. The third would have cost around four days and more storage on a server with 4 GB. So we chose the middle path.

In house building, this is the final inspection: a list of items is ticked off, and then the warranty period begins, during which it becomes clear whether the house holds up. The criteria in ADR-0029 cover three areas. For usage, every website responds with a valid certificate, and a new version reaches the cluster within 30 minutes without any manual action. In operations, I learn of an outage within 15 minutes on my phone, a rebuild brings all sites back within an hour, and every alert has a runbook that has been tested in a drill with an intentional fault. The Service Level Objective is 99 per cent availability per month, measured from the outside. That comes to a little over seven hours of downtime, which sounds generous, but with a single server there is nothing more serious to promise.

## Result

If all criteria are met, a pull request checks them off with evidence, and my merge is the acceptance. The state then gets the version `v1.0.0-rc.1`, and if the platform stays free of any blocking incident for 14 days, that exact state becomes `v1.0.0`. That gives the fruehlux roadmap a clear end, and next up are monitoring and the emergency drill.

There is one point where the house-building comparison falls short: a house hardly changes after people move in. A platform gets new versions every week, so the criteria continue to apply after the release.

**What I take from this:** Release criteria in the style of a Production Readiness Review turn “stable” into a testable statement. An SLO has to fit the architecture, and a probation period for the Release Candidate shows whether the criteria hold up in operation.
