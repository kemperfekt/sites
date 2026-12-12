---
title: "When is a platform stable?"
date: 2026-12-12
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "bb0cfcefea24aea4"
machineTranslated: true
---

On fruehlux, my websites and WuffChat now run, so the applications are further along than the operation of the platform underneath them. Before I call it stable, I wanted to define what that actually means. That is now in ADR-0029, as criteria for an initial release candidate.

## Context

Of the nine stories in the MVP, six were done and one was practically done. Still open were monitoring and a runbook with an emergency drill. But my aim goes beyond the MVP: the platform should be usable without restriction, run without daily maintenance, and recover to the desired state after disruptions. For that, I needed a name, testable criteria, and a step at which this state is officially reached, so that “stable” is not just a feeling.

## Approach

First we looked at how this is usually handled in software development. An MVP proves an idea with known gaps, in alpha and beta the functions are still changing, and a release candidate is a version that is considered shippable: from that point on, only bug fixes are added, and if nothing blocking turns up in a test phase, exactly that state becomes the release. In operations, there is also the production readiness review, a checklist covering monitoring, alerts, runbooks, recovery, security and capacity before something goes live.

Three options were on the table: simply call the current state stable, make a release candidate with criteria and a probation period, or first build a complete enterprise foundation with signed images and a second environment. To be honest, the first option was not one, because the outage on 11 December was noticed in the browser, not through an alert. The third would have cost around four more days and more storage on a server with 4 GB. So the middle way it was.

The criteria are split into three groups. For usage, it is about each website responding with a valid certificate and a new application version being on the cluster within 30 minutes without any manual intervention. For operations, it is about me being informed on my phone within 15 minutes if something fails, that a rebuild works without copied values and all pages are back within an hour, and that there is a runbook for every alert and a drill with an intentionally introduced error has taken place. As a service level objective, or availability target, the figure is 99 per cent per month for each public address, measured from outside. That is a good seven hours of downtime per month, which sounds little, but with a single server it would not be serious to promise more. For security and costs, it is about there being no open critical findings, costs staying within the limits, and keys actually having been rotated once.

## Result

When all criteria are met, a pull request checks them off with evidence, namely links to runs, alerts and the log of the drill, and my merge is the acceptance. Then the state gets the version `v1.0.0-rc.1`, and for 14 days only bug fixes are added. If the platform stays free of a blocking incident during that time, exactly that state becomes `v1.0.0`; otherwise there is a second candidate with a new deadline. The applications on the platform decide their own releases. For fruehlux, that means the roadmap now has a clear end, and next up are the monitoring and the emergency drill.
