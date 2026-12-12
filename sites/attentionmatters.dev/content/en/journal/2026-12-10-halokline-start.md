---
title: "First the rules, then the model"
description: "Why the halokline research project on local language models starts with a definition of ready, reproducibility and teach-back instead of a benchmark."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["halokline"]
tags: ["halokline", "forschung", "llm", "governance", "lernen"]
sourceHash: "808d7adf4ad4e2cc"
machineTranslated: true
---

## Context

A quick benchmark tempts one to make claims that the experiment does not support. halokline is my research project on language models: how to choose them, run them locally, adapt them, evaluate them and integrate them into applications. From my other projects I knew that rules not written into the repository from the start are a pain to add later. In research, there is also the added requirement that results are only worth anything if they can be repeated. For now, the work is being done on existing hardware, an Apple M1 with 16 GB of memory.

## Approach

So on 10 December we wrote the rules first, before the first experiment. halokline takes over the shared quality base from my projects, adapted for research: the quality goals are the security and provenance of models and data, reproducibility, model quality, resource use and interchangeability.

Experiments have their own definition of ready, meaning a clear question, a pre-defined evaluation method, clarified data rights and resource limits. The definition of done requires configuration, model version, data provenance and environment to be documented, and failed attempts are kept as well. Performance targets only come once there is a measured baseline.

Unlike in the other projects, nothing is merged automatically here. The work is done in weekly sprints, and at the end there is a review with teach-back, where I explain what I have learnt myself and transfer it to a new task. Technical completion and understanding are deliberately treated as separate things, because one does not prove the other.

## Result

The repository now contains working instructions for the agents, the adopted quality base with its deviations, and a research agenda. The actual research question is still open, and that is intentional: it should be chosen rather than arising from the first available model. The first sprint defines the question, measures a local baseline with a runtime environment chosen via an ADR, and sets up initial checks in CI.

**What I take from this:** experiments with language models need a definition of ready with a research question and evaluation method before the first run, otherwise the model decides the question. Reproducibility (model version, configuration, data provenance) and documented failures are the basis of any reliable statement, and teach-back separates finishing from understanding.
