---
title: "Who watches the watch?"
description: "How we separated fruehlux monitoring from the cluster: Prometheus, Grafana and Loki on separate infrastructure, metrics pushed over Tailscale, and a Dead Man's Switch at healthchecks.io."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
sourceHash: "4190938751dbdc65"
machineTranslated: true
---

## Context

Monitoring that runs on the server it is watching goes down with it. It is like an alarm system on the same circuit as the house: if the power fails, the siren falls silent too.

That was exactly how fruehlux was first planned: Prometheus, Grafana and Loki, the usual tools for metrics, dashboards and logs, were meant to run in the cluster, alongside the apps. That is why I decided to run monitoring on separate infrastructure (ADR-0034). It is now the control centre where the alarm system is connected.

## Approach

A control centre outside still needs to know what is happening in the house. If a guard drives by regularly and checks, the house needs a door left open for them. If, on the other hand, the system in the house reports to the control centre of its own accord, all doors stay shut. In monitoring, that means pull or push, and we chose push. Grafana Alloy, a small agent in the cluster, collects metrics and logs and sends them via Remote Write over Tailscale, a private network between the computers, to the monitoring infrastructure. That means no new port is open on the server, and after rebuilding the cluster nothing needs to be changed there. If the other side is briefly unavailable, Alloy buffers the data and delivers it afterwards.

That only shifts the original question, though: who notices if the control centre itself fails? An alarm that is never sent goes unnoticed. The answer comes from the railway, from the driver’s dead man’s switch, and in monitoring it is called a Dead Man's Switch. It is not an alarm that triggers the message, but the absence of a sign of life. Every five minutes, Grafana sends a heartbeat to healthchecks.io, a service outside my infrastructure. If ten minutes pass without one because the monitoring server, its internet connection, Prometheus or Grafana fail, healthchecks.io raises the alarm itself.

One part of the control-centre image falls short: there, people check whether an alarm is real. For us, that is decided in advance: every alert rule is stored as code in the repository.

## Result

Since 20 December, monitoring has been running separately from the cluster. If the server fails, monitoring keeps running and sends me a push notification on my phone. If monitoring fails, the dead man’s switch reports it.

It is not free, of course: a second infrastructure also needs maintaining.

What I take from this is: monitoring belongs on separate infrastructure, otherwise it collapses with what it is watching. Push instead of pull keeps the server’s attack surface small, and a Dead Man's Switch at an external service answers the question of who watches the watch.
