---
title: "Measuring what klarflux does not show"
description: "How klarflux will in future evaluate its AI steps in two layers: offline evaluation as a quality gate, field evaluation every 14 days against real decisions, and a recall probe that assigns a cause to every missed role."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
sourceHash: "8e9cc7a7cae35277"
machineTranslated: true
---

## Context

A net only shows the fish it catches. It is the same with klarflux: a role that gets filtered out never appears to me, so I cannot miss it either.

AI is involved in seven steps of klarflux, from the search behind the LinkedIn alerts through role fit to the application documents. So far, they have been checked in two ways. The offline evaluation on synthetic test sets runs with every change to the prompt, model or test set as a {{< g "quality-gate" >}}quality gate{{< /g >}} and protects against regressions, but says nothing about real job ads. Individual analyses answer a specific concern, each with its own measures, and after that no one looks again.

## Approach

On 14 December, we therefore set up the {{< g "evaluation" >}}evaluation{{< /g >}} in a new {{< g "adr" >}}ADR{{< /g >}}, as a reference for all AI steps in the project. The offline evaluation remains the gate. In addition, there is to be a field evaluation on real data, running every 14 days and only giving a signal, so it never blocks a merge or a run. My own decisions serve as ground truth: a role is relevant if I keep it or if I want to apply for it. Each AI step gets a fixed set of metrics, and a rate from fewer than 20 rated roles appears as “too few” rather than as a number, so no one draws conclusions from noise.

That leaves the net from the beginning. For that there is the {{< g "precision-und-recall" >}}recall{{< /g >}} probe, which we built on 16 December as the first part. Every 14 days, a Claude session looks in fixed places I have approved for open roles that would fit, and places them in an inbox. Code does the rest: it compares each role with the existing set and assigns it exactly one cause, for example filtered out by the title rule, the role fit, a must-have or the location, or never delivered by the source. Finding is judgement, counting is procedure, and that keeps the causes traceable.

The results go into their own table, one row per metric with period, AI step and sample size. The names are chosen so that later they can be used unchanged as OpenMetrics values in monitoring with Prometheus and Grafana.

The first real run admittedly failed because of the Google Sheets API read quota, as the new step read twelve worksheets even though the inbox was empty. Since then, it only reads when there is something to check, and it repeats reads with backoff. It deliberately does not repeat writes, so that no row is created twice.

## Result

The first part is in place: the recall probe has a fixed rhythm and assigns a cause to every missed role. Whether a change to the alerts has done harm should in future be answered by the latest evaluation. The metrics for the other AI steps and the comparison with a second model in {{< g "shadow-mode" >}}shadow mode{{< /g >}} will follow as separate stories.

**What I take from this:** I can check for myself whether a selection contains good results (precision). To find results that were missed (recall), I need an independent sample. From that I can work out which part of the selection process has to be improved.
