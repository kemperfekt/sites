---
title: "Measuring what klarflux does not show"
description: "How klarflux evaluates its AI steps in two layers: offline evaluation as a quality gate, field evaluation every 14 days against real decisions, and a recall probe that assigns a cause to every missed case."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
sourceHash: "c0e4a0115ef486a3"
machineTranslated: true
---

## Context

A net only shows the fish it catches. It is the same with klarflux: a job that is filtered out is never shown to me, and so I can never miss it either. AI helps decide at seven points in klarflux, called touchpoints in the ADR, from searching behind the LinkedIn alerts to matching roles and application documents. So far, they have been checked in two ways. The offline evaluation on synthetic test sets runs before every merge as a quality gate and protects against regressions, but says nothing about real listings. Individual analyses answer a specific concern, each with its own measures, and then no one looks again.

## Approach

On 14 December we therefore reworked the evaluation in an ADR, as a reference for all AI steps in the project. The offline evaluation remains the gate. In addition, there is a field evaluation on real data, which runs every 14 days and only provides a signal, so it never blocks a merge or a run. My own decisions serve as ground truth: a job is relevant if I keep it or want to apply for it. Each touchpoint gets a fixed set of metrics, and a rate based on fewer than 20 assessed jobs appears as “too few” rather than a number, so no one draws conclusions from noise.

That leaves the net from the beginning. For this there is the recall probe, which we implemented on 16 December as the first part. Every 14 days, a Claude session searches in fixed places that I have approved for open jobs that would fit, and places them in an inbox. Code does the rest: it compares each job with the existing set and assigns it exactly one cause, such as filtered out by the title rule, role fit, a must-have, or location, or never delivered by the source. Finding is judgment, counting is process, and so the causes remain traceable.

The results end up in a separate table, one row per metric with period, touchpoint and sample size. The names are chosen so that they can later be used unchanged as OpenMetrics values in monitoring with Prometheus and Grafana.

To be honest, the first real run failed because of the read quota of the Google Sheets API, as the new step read twelve tabs even though the inbox was empty. Since then it only reads when there is something to check, and it repeats read requests with backoff. It deliberately does not repeat write requests, so that no row is created twice.

## Result

Instead of one analysis per concern, klarflux now has a cadence, fixed metrics and a cause for every missed job. Whether a change to the alerts has done harm should in future be answered by the latest evaluation. The metrics for the other touchpoints and challengers, such as a second model running in shadow mode, will follow as separate stories.

**What I take from this:** Precision can be measured against my own decisions, recall only with a sample from outside. A robust evaluation of LLM systems therefore needs both: an offline evaluation as a quality gate against regressions, and a field evaluation with ground truth from real decisions, fixed metrics, a minimum sample size, and a taxonomy of error causes for every miss.
