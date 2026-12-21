---
title: "Measuring what klarflux does not show"
description: "How klarflux evaluates its AI steps in two layers: offline evaluation as a quality gate, field evaluation every 14 days against real decisions, and a recall probe that assigns a cause to every missed case."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
sourceHash: "31bcda60f803fa48"
machineTranslated: true
---

## Context

A net only shows the fish it catches. It is the same with klarflux: a role that is filtered out is never visible to me, so I cannot miss it either. AI helps decide in klarflux at seven points, called touchpoints in the ADR, from the search behind the LinkedIn alerts through role fit to the application documents. So far, these have been checked in two ways. The offline evaluation on synthetic test sets runs before every merge as a quality gate and protects against regressions, but says nothing about real adverts. Individual analyses answer a specific concern, each with its own measures, and then nobody looks again.

## Approach

On 14 December, we therefore set up the evaluation anew in an ADR, as a reference for all AI steps in the project. The offline evaluation remains the gate. In addition, there is a field evaluation on real data, which runs every 14 days and only gives a signal, so it never blocks a merge or a run. My own decisions serve as ground truth: a role is relevant if I keep it or want to apply for it. Each touchpoint gets a fixed set of metrics, and a rate of fewer than 20 rated roles appears as “too few” rather than as a number, so that nobody draws conclusions from noise.

That leaves the net from the beginning. For that there is the recall probe, which we implemented on 16 December as the first part. Every 14 days, a Claude session searches at fixed places that I have approved for open roles that would fit, and puts them into an inbox basket. The rest is done by code: it matches each role against the inventory and assigns it exactly one cause, for example filtered out by the title rule, the role fit, a must-have or the location, or never delivered by the source. Finding is judgement, counting is procedure, and so the causes remain traceable.

The results go into a separate table, one row per metric with period, touchpoint and sample size. The names are chosen so that they can later fit unchanged as OpenMetrics values into monitoring with Prometheus and Grafana.

To be honest, the first real run failed on the read quota of the Google Sheets API, because the new step read twelve spreadsheets even though the inbox basket was empty. Since then, it only reads when there is something to check, and repeats read access with backoff. It deliberately does not retry write access, so that no row is created twice.

## Result

Instead of one analysis per concern, klarflux now has a rhythm, fixed metrics and a cause for every missed role. Whether a change to the alerts has done harm should now be answered by the latest evaluation. The metrics of the other touchpoints and challengers, such as a second model in shadow mode, will follow as separate stories.

In one respect, the image of the net falls short: a fisher cannot count what slips through the mesh. The recall probe does exactly that, although only as a sample at fixed places.

**What I take from this:** precision can be measured against one’s own decisions, recall only with an outside sample. A robust evaluation of LLM systems therefore needs both: an offline evaluation as a quality gate against regressions and a field evaluation with ground truth from real decisions, fixed metrics, a minimum sample and a taxonomy of error causes for every miss.
