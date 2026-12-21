---
title: "Measuring what klarflux does not show"
description: "How klarflux evaluates its AI steps in two layers: offline evaluation as a quality gate, field evaluation every 14 days against real decisions, and a recall probe that assigns a cause to every missed case."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
sourceHash: "86f3fb664fa1f152"
machineTranslated: true
---

## Context

A net only shows the fish it catches. It is the same with klarflux: a role that gets filtered out is never visible to me, so I cannot miss it either. AI helps decide in klarflux at seven points, called touchpoints in the {{< g "adr" >}}ADR{{< /g >}}, from the search behind the LinkedIn alerts to role fit and the application documents. So far they have been checked in two ways. The offline evaluation on synthetic test sets runs before every merge as a {{< g "quality-gate" >}}quality gate{{< /g >}} and protects against regressions, but says nothing about real job ads. Individual analyses answer one specific concern, each with its own measures, and after that nobody looks again.

## Approach

On 14 December, we therefore set up the {{< g "evaluation" >}}evaluation{{< /g >}} in a new ADR as the reference for all AI steps in the project. The offline evaluation remains the gate. Added to that is a field evaluation on real data that runs every 14 days and only gives a signal, so it never blocks a merge or run. My own decisions serve as the ground truth: a role is relevant if I keep it or want to apply for it. Each touchpoint gets a fixed set of metrics, and a rate from fewer than 20 rated roles appears as “too few” rather than as a number, so that nobody draws conclusions from noise.

That leaves the net from the beginning. For this there is the {{< g "precision-und-recall" >}}recall{{< /g >}} probe, which we implemented on 16 December as the first part. Every 14 days, a Claude session searches fixed places that I have approved for open roles that would fit, and puts them into an incoming basket. Code does the rest: it compares each role with the existing inventory and assigns it to exactly one cause, such as filtered out by the title rule, role fit, a must-have, or location, or never delivered by the source. Finding is judgement, counting is procedure, and so the causes remain traceable.

The results go into a separate table, one row per metric with period, touchpoint and sample size. The names are chosen so that they can later be used unchanged as OpenMetrics values in monitoring with Prometheus and Grafana.

To be fair, the first real run failed because of the read quota of the Google Sheets API, since the new step read twelve worksheets even though the incoming basket was empty. Since then it only reads when there is something to check, and it repeats read access with backoff. It deliberately does not repeat write access, so that no row is created twice.

## Outcome

Instead of one analysis per concern, klarflux now has a rhythm, fixed metrics and a cause for every missed role. Whether a change to the alerts has done harm should in future be answered by the latest evaluation. The metrics for the other touchpoints and challengers, such as a second model in shadow mode, will follow as separate stories.

In one respect, the net image falls short: a fisherman cannot count what slips through the mesh. The recall probe does exactly that, even if only as a sample at fixed places.

**What I take away from this:** precision can be measured against one’s own decisions, recall only with an external sample. A robust evaluation of LLM systems therefore needs both: an offline evaluation as a quality gate against regressions and a field evaluation with ground truth from real decisions, fixed metrics, a minimum sample and a taxonomy of error causes for every miss.
