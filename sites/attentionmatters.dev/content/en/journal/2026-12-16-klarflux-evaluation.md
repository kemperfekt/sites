---
title: "Measuring what klarflux does not show"
description: "How klarflux evaluates its AI steps in two layers: offline evaluation as a quality gate, field evaluation every 14 days against real decisions, and a recall probe that assigns a cause to every missed case."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
sourceHash: "944b3ffa3bc56096"
machineTranslated: true
---

## Context

A net only shows the fish it catches. It is the same with klarflux: a role that is sorted out is never seen again, and so I cannot miss it. AI helps decide in seven places in klarflux, in the {{< g "adr" >}}ADR{{< /g >}} called touchpoints, from the search behind the LinkedIn alerts through to role fit and the application documents. So far, they have been checked in two ways. The offline evaluation on synthetic test sets runs before every merge as a {{< g "quality-gate" >}}quality gate{{< /g >}} and protects against regressions, but says nothing about real listings. Individual analyses answer a specific concern, each with its own measure, and after that nobody looks again.

## Approach

On 14 December, I therefore set up the {{< g "evaluation" >}}evaluation{{< /g >}} in a new ADR, as a reference for all AI steps in the project. The offline evaluation remains the gate. In addition, there is a field evaluation on real data that runs every 14 days and only gives a signal, so it never blocks a merge or a run. My own decisions serve as the ground truth: a role is relevant if I keep it or want to apply for it. Each touchpoint gets a fixed set of metrics, and a rate based on fewer than 20 rated roles appears as “too few” rather than as a number, so that nobody draws conclusions from noise.

That leaves the net from the start. For this there is the {{< g "precision-und-recall" >}}recall{{< /g >}} probe, which we implemented on 16 December as the first part. Every 14 days, a Claude session looks in fixed places that I have approved for open roles that would fit, and puts them into an inbox. Code takes care of the rest: it compares each role with the inventory and assigns it to exactly one cause, for example filtered out by the title rule, role fit, a must-have or location, or never delivered by the source. Finding is judgement, counting is procedure, and so the causes remain traceable.

The results go into a separate table, one row per metric with period, touchpoint and sample size. The names are chosen so that they can later be used unchanged as OpenMetrics values in monitoring with Prometheus and Grafana.

To be fair, the first real run failed because of the read quota of the Google Sheets API, since the new step read twelve sheets even though the inbox was empty. Since then, it only reads when there is something to check, and it retries read access with backoff. It deliberately does not retry write access, so that no row is created twice.

## Result

Instead of one analysis per concern, klarflux now has a cadence, fixed metrics and a cause for every missed role. Whether a change to the alerts has done harm is something the latest evaluation should answer in future. The metrics for the other touchpoints and challengers, such as a second model in shadow mode, will follow as separate stories.

**What I take from this:** Precision can be measured against my own decisions, recall only with an external sample. A robust evaluation of LLM systems therefore needs both: an offline evaluation as a quality gate against regressions, and a field evaluation with ground truth from real decisions, fixed metrics, a minimum sample, and a taxonomy of error causes for every miss.
