---
title: "Who watches the watcher?"
description: "How I separated fruehlux monitoring from the cluster: Prometheus, Grafana and Loki on separate infrastructure, metrics pushed over Tailscale, and a Dead Man's Switch at healthchecks.io."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
sourceHash: "9c48f2741fc9e6fd"
machineTranslated: true
---

## Context

Monitoring that runs on the server it is watching goes down with it. It is like an alarm system on the same circuit as the house: if the power fails, the siren stays silent too.

That is exactly how fruehlux was originally planned: Prometheus, Grafana and Loki, the usual tools for metrics, dashboards and logs, were meant to run in the cluster, alongside the apps. So I decided to run the monitoring on separate infrastructure (ADR-0034). It is now the control room where the alarm system is connected.

## Approach

A control room outside still has to know what is happening in the house. If a guard drives by regularly and checks, the house needs a door that stays open for them. If, on the other hand, the system in the house reports to the control room by itself, all the doors can stay shut. In monitoring, that means pull or push, and we chose push. Grafana Alloy, a small agent in the cluster, collects metrics and logs and sends them via Remote Write over Tailscale, a private network between the machines, to the monitoring infrastructure. This means no new port is open on the server, and after rebuilding the cluster nothing there needs to be changed. If the other side is briefly unavailable, Alloy buffers the data and delivers it afterwards.

That only shifted the original question, though: who notices if the control room itself fails? An alarm that is never sent goes unnoticed. The answer comes from railways, from the {{< g "totmannschalter" >}}Totmannschalter{{< /g >}} used by train drivers, and in monitoring it is called a Dead Man's Switch. It is not an alarm that triggers the message, but a missing sign of life. Grafana sends a heartbeat to healthchecks.io every five minutes, a service outside my infrastructure. If it stops for ten minutes because the monitoring server, its internet connection, Prometheus or Grafana fail, healthchecks.io raises the alarm itself.

There is one point where the control room analogy falls short: there, people check whether an alarm is genuine. For us, that is decided in advance: every alert rule is stored as code in the repository.

## Outcome

Since 20 December, monitoring has been running separately from the cluster. If the server fails, monitoring keeps running and reports it to my phone as a push notification. If monitoring fails, the Dead Man's Switch reports it.

It does not come for free: a second infrastructure needs to be maintained too.

What I take from this: monitoring belongs on separate infrastructure, otherwise it collapses together with what it is observing. Push instead of pull keeps the server's attack surface small, and a Dead Man's Switch with an external service answers the question of who watches the watcher.
