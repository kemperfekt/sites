---
title: "First the rules, then the model"
description: "Why the halokline research project on local language models starts with a definition of ready, reproducibility and teach-back instead of a benchmark."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["halokline"]
tags: ["halokline", "forschung", "llm", "governance", "lernen"]
sourceHash: "e7a2db25da51ea29"
machineTranslated: true
---

## Context

A quick benchmark tempts you into making claims that the experiment does not support. In sport, the rules are therefore fixed before kick-off; otherwise, whoever changes them during the game wins. halokline is my research project on language models: how to choose them, run them locally, adapt them, evaluate them and integrate them into applications. From my other projects, I knew that rules not written into the repository from the start are later a nuisance to add. In research, there is also the fact that results only matter if they can be repeated. Work initially takes place on existing hardware, an Apple M1 with 16 GB of memory.

## Approach

So on 10 December we wrote the rules before the first experiment. halokline takes over the shared quality baseline from my projects, adapted for research: the quality goals are the safety and provenance of models and data, reproducibility, model quality, resource consumption and interchangeability.

Experiments have their own definition of ready, that is, a clear question, a pre-defined evaluation method, clarified data rights and resource limits. The definition of done requires that configuration, model version, data provenance and environment are documented, and failed attempts are kept as well. Performance goals only come once a measured baseline exists.

Unlike in the other projects, nothing is merged automatically here. Work happens in weekly sprints, and at the end there is a review with teach-back, where I explain what I have learned myself and transfer it to a new task. Being technically finished and being understood are deliberately treated as separate things, because one does not prove the other.

## Result

The repository now contains working instructions for the agents, the shared quality baseline with its deviations, and a research agenda. The actual research question is still open, and that is intentional: it should be chosen, rather than emerging from the first available model. The first sprint defines the question, measures a local baseline with a runtime environment chosen via {{< g "adr" >}}ADR{{< /g >}}, and sets up initial checks in CI.

**What I take away from this:** experiments with language models need a definition of ready with a research question and evaluation method before the first run, otherwise the model determines the question. Reproducibility (model version, configuration, data provenance) and documented failures are the basis of any reliable statement, and teach-back separates completion from understanding.
