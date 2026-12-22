---
title: "Measuring what klarflux does not show"
description: "How klarflux will in future evaluate its AI steps in two layers: offline evaluation as a quality gate, field evaluation every 14 days against real decisions, and a recall probe that assigns a cause to every missed case."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
sourceHash: "d14b388ca05cd98a"
machineTranslated: true
---

## Context

A net only shows the fish it catches. It is the same with klarflux: a role that gets filtered out never appears to me, so I cannot miss it either. AI helps decide at seven points in klarflux, called touchpoints in the {{< g "adr" >}}ADR{{< /g >}}, from searching behind the LinkedIn alerts through role fit to the application documents. So far, they have been checked in two ways. The offline evaluation on synthetic test sets runs with every change to the prompt, model or test set as a {{< g "quality-gate" >}}quality gate{{< /g >}} and protects against regressions, but says nothing about real job ads. Individual analyses answer a specific concern, each with its own measures, and after that no one looks again.

## Approach

On 14 December, we therefore set up the {{< g "evaluation" >}}evaluation{{< /g >}} in a new ADR, as a reference for all AI steps in the project. The offline evaluation remains the gate. In addition, there is to be a field evaluation on real data, running every 14 days and only giving a signal, so it never blocks a merge or a run. My own decisions serve as ground truth: a role is relevant if I keep it or if I want to apply for it. Each touchpoint gets a fixed set of metrics, and a rate from fewer than 20 rated roles appears as “too few” rather than as a number, so no one draws conclusions from noise.

That leaves the net from the beginning. For that there is the {{< g "precision-und-recall" >}}recall{{< /g >}} probe, which we implemented first on 16 December. Every 14 days, a Claude session looks in fixed places I have approved for open roles that would fit, and places them in an intake basket. Code does the rest: it compares each role with the existing set and assigns it exactly one cause, for example filtered out by the title rule, the role fit, a must-have or the location, or never delivered by the source. Finding is judgement, counting is procedure, and that keeps the causes traceable.

The results go into their own table, one row per metric with period, touchpoint and sample size. The names are chosen so that later they can be used unchanged as OpenMetrics values in monitoring with Prometheus and Grafana.

The first real run admittedly failed because of the Google Sheets API read quota, as the new step read twelve worksheets even though the intake basket was empty. Since then, it only reads when there is something to check, and it repeats reads with backoff. It deliberately does not repeat writes, so that no row is created twice.

## Result

The first part is in place: the recall probe has a fixed rhythm and assigns a cause to every missed role. Whether a change to the alerts has done harm should in future be answered by the final evaluation. The metrics for the other touchpoints and challengers, such as a second model in shadow mode, will follow as separate stories.

**What I take from this:** precision can be measured against my own decisions, recall only with a sample from outside. A reliable evaluation of LLM systems therefore needs both: an offline evaluation as a quality gate against regressions, and a field evaluation with ground truth from real decisions, fixed metrics, a minimum sample and a taxonomy of error causes for every miss.
