---
title: "Who watches the watchman?"
description: "How we separated fruehlux monitoring from the cluster: Prometheus, Grafana and Loki on separate infrastructure, metrics pushed over Tailscale, and a Dead Man's Switch at healthchecks.io."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
sourceHash: "9e8abec70545bcbb"
machineTranslated: true
---

## Context

Monitoring that runs on the server it is watching fails with it. It is like an alarm system on the same circuit as the house: if the power goes out, the siren stays silent too.

That was exactly how it was first planned for fruehlux: Prometheus, Grafana and Loki, the usual tools for metrics, dashboards and logs, were meant to run in the cluster, alongside the apps. So I decided to run monitoring on separate infrastructure (ADR-0034). It is now the control room where the alarm system is connected.

## Approach

A control room outside still has to know what is happening in the house. If a security guard drives past regularly and checks, the house needs a door left open for them. If, on the other hand, the system in the house reports to the control room by itself, all doors stay closed. In monitoring terms, that is pull or push, and we chose push. Grafana Alloy, a small agent in the cluster, collects metrics and logs and sends them via Remote Write over Tailscale, a private network between computers, to the monitoring infrastructure. This means no new port is open on the server, and nothing needs to be changed there after rebuilding the cluster. If the other side is briefly unavailable, Alloy buffers the data and sends it later.

That said, this only shifted the original question: who notices if the control room itself fails? An alarm that is never sent goes unnoticed. The answer comes from the railway, from the train driver’s {{< g "totmannschalter" >}}dead man’s switch{{< /g >}}, and in monitoring it is called a Dead Man's Switch. It is not an alarm that triggers the message, but a missing sign of life. Every five minutes, Grafana sends a heartbeat to healthchecks.io, a service outside my infrastructure. If it does not arrive for ten minutes because the monitoring server, its internet connection, Prometheus or Grafana fail, healthchecks.io sounds the alarm itself.

Whether an alarm is real is defined beforehand by each alert rule, as code in the repository.

## Result

Since 20 December, monitoring has been running separately from the cluster. If the server fails, monitoring carries on and sends a push notification to my phone. If monitoring fails, the dead man’s switch reports it.

It is not free, of course: a second infrastructure also needs to be maintained.

What I take away from this: monitoring belongs on separate infrastructure, otherwise it falls together with what it is watching. Push instead of pull keeps the server’s attack surface small, and a Dead Man's Switch at an external service answers the question of who watches the watchman.
