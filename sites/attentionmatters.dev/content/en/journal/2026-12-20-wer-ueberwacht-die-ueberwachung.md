---
title: "Who watches the watchers?"
description: "How I separated fruehlux monitoring from the cluster: Prometheus, Grafana and Loki on separate infrastructure, metrics pushed over Tailscale, and a Dead Man's Switch at healthchecks.io."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
sourceHash: "26a7fa6c7a87fa02"
machineTranslated: true
---

## Context

Monitoring that runs on the server it is watching goes down with it. It is like an alarm system on the same circuit as the house: if the power fails, the siren falls silent too.

That is exactly how fruehlux was planned at first: Prometheus, Grafana and Loki, the usual tools for metrics, dashboards and logs, were supposed to run in the cluster, alongside the apps. So I decided to run the monitoring on separate infrastructure (ADR-0034). It is now the control room, where the alarm system is connected.

## Approach

A control room outside still needs to know what is happening in the house. If a security guard drives past regularly and checks, the house needs a door that is open for him. If, on the other hand, the system in the house reports to the control room of its own accord, all the doors can stay shut. In monitoring, that means pull or push, and we chose push. Grafana Alloy, a small agent in the cluster, collects metrics and logs and sends them via Remote Write over Tailscale, a private network between the machines, to the monitoring infrastructure. That means no new port is open on the server, and after rebuilding the cluster, nothing needs to be changed on the monitoring side. If the other end is briefly unavailable, Alloy buffers the data and sends it later.

But that only shifted the original question: who notices if the control room itself fails? An alarm that is never sent is noticed by nobody. The answer comes from railways, from the driver’s {{< g "dead mans switch" >}}dead man’s switch{{< /g >}}, and in monitoring it is called a Dead Man's Switch. It is not an alarm that triggers the message, but a missing sign of life. Every five minutes, Grafana sends a heartbeat to healthchecks.io, a service outside my infrastructure. If it goes missing for more than a quarter of an hour because the monitoring server, its internet connection, Prometheus or Grafana fail, healthchecks.io raises the alarm itself.

When an alarm fires is defined in advance, as code in the repository.

## Result

Since 20 December, monitoring has been running separately from the cluster. If the server fails, monitoring carries on and reports it by push notification to my phone. If monitoring fails, the dead man’s switch reports it.

It is not free, of course: a second infrastructure needs maintenance too.

**What I take from this:** monitoring belongs on separate infrastructure, otherwise it collapses together with what it is watching. Push instead of pull keeps the server’s attack surface small, and a Dead Man's Switch at an external service answers the question of who watches the watchers.
