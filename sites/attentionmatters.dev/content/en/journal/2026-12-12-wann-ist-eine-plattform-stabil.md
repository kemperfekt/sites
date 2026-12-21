---
title: "When is a platform stable?"
description: "How ADR-0029 sets verifiable criteria for a release candidate for fruehlux, with a Production Readiness Review and an SLO of 99 percent."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
sourceHash: "646a4df45e9f241f"
machineTranslated: true
---

## Context

“Stable” is a feeling as long as no one writes down what it means. fruehlux now runs my websites and WuffChat, so the applications are further along than the operations beneath them. Of nine MVP stories, six were done; what was still open was monitoring, {{< g "runbook" >}}runbook{{< /g >}} and a disaster drill. But my goal goes beyond the MVP: the platform should run without daily care and bring itself back to the desired state after incidents.

## Approach

We first looked at how the industry handles this. A {{< g "release-candidate" >}}release candidate{{< /g >}} is a version you consider ready to ship, after which only bug fixes are added. In operations, there is the Production Readiness Review, a checklist covering monitoring, alerts, runbooks, recovery and security.

There were three options: simply call today’s state stable, use a release candidate with criteria and a probation period, or build a complete enterprise base first with signed images and a second environment. The first option was ruled out because the outage on 11 December was noticed in the browser, not through an alert. The third would have cost around four days and more storage on a server with 4 GB. So we chose the middle path.

In house building, this is the formal acceptance: a list of items is ticked off, and then the warranty period begins, during which it becomes clear whether the house holds up. The criteria in ADR-0029 cover three areas. For usage, every website responds with a valid certificate, and a new version reaches the cluster within 30 minutes without manual intervention. In operations, I learn about an outage within 15 minutes on my phone, a rebuild brings all sites back within an hour, and every alert has a runbook that has been tested in a drill with an intentional fault. The Service Level Objective is 99 percent availability per month, measured from the outside. That comes to a little over seven hours of downtime, which sounds generous, but with a single server there is nothing more serious to promise.

## Result

Once all criteria are met, a pull request ticks them off with evidence, and my merge is the acceptance. The state then gets version `v1.0.0-rc.1`, and if the platform stays free of a blocking incident for 14 days, that exact state becomes `v1.0.0`. That gives the fruehlux roadmap a clear ending, and monitoring and the disaster drill are next.

There is one point where the house-acceptance analogy falls short: a house hardly changes after you move in. A platform gets new versions every week, so the criteria continue to apply after the release.

**What I take from this:** Release criteria in the style of a Production Readiness Review turn “stable” into a verifiable statement. An SLO has to fit the architecture, and a probation period for the release candidate shows whether the criteria hold up in operations.
