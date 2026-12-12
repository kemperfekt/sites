---
title: "When is a platform stable?"
description: "How ADR-0029 defines verifiable criteria for a release candidate for fruehlux, with a Production Readiness Review and an SLO of 99 per cent."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "19c675dede0c781e"
machineTranslated: true
---

## Context

“Stable” is a feeling as long as no one writes down what it means. On fruehlux, my websites and WuffChat now run there, so the applications are further along than the operation underneath them. Of nine MVP stories, six were done; still open were monitoring, a runbook and an emergency drill. But my goal goes beyond the MVP: the platform should run without daily care and recover to the intended state by itself after disruptions.

## Approach

First, we looked at how the industry handles this. A release candidate is a version that you consider ready to ship, after which only bug fixes are added. In operations, there is the Production Readiness Review, a checklist covering monitoring, alerts, runbooks, recovery and security.

Three paths were up for choice: simply calling the current state stable, a release candidate with criteria and a probation period, or first building a complete enterprise base with signed images and a second environment. The first path was ruled out because the outage on 11 December was noticed in the browser, not by an alert. The third would have taken around four days and more storage on a server with 4 GB. So we chose the middle path.

The criteria in ADR-0029 cover three areas. For usage, every website responds with a valid certificate, and a new version reaches the cluster within 30 minutes without any manual step. For operations, I learn about an outage within 15 minutes on my phone, a rebuild brings all sites back within an hour, and every alert has a runbook that has been tested in an exercise with a deliberate fault. The Service Level Objective is 99 per cent availability per month, measured from the outside. That works out to a little over seven hours of downtime, which sounds generous, but with a single server it is not serious to promise more.

## Result

Once all criteria are met, a pull request checks them off with evidence, and my merge is the acceptance. The state then gets the version `v1.0.0-rc.1`, and if the platform stays free of any blocking incident for 14 days, exactly this state becomes `v1.0.0`. That gives the fruehlux roadmap a clear end, and next up are monitoring and the emergency drill.

**What I take from this:** Release criteria in the style of a Production Readiness Review turn “stable” into something that can be checked. An SLO has to fit the architecture, and a probation period for the release candidate shows whether the criteria hold up in operation.
