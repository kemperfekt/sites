---
title: "First the rules, then the model"
description: "Why the halokline research project on local language models starts with Definition of Ready, reproducibility and teach-back rather than with a benchmark."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["halokline"]
tags: ["halokline", "forschung", "llm", "governance", "lernen"]
sourceHash: "862678e6a6272704"
machineTranslated: true
---

## Context

A quick benchmark tempts you into making claims that the experiment cannot support. In sport, the rules are therefore set before the whistle blows; otherwise the winner is whoever changes them during the game. halokline is my research project on language models: how to select them, run them locally, adapt them, evaluate them and integrate them into applications. From my other projects, I knew that rules not written into the repository from the start are hard to add later. In research, there is also the fact that results are only worth something if they can be repeated. For now, I am working on existing hardware, an Apple M1 with 16 GB of memory.

## Approach

So on 10 December we wrote the rules before the first experiment. halokline takes over the shared quality baseline from my projects, adapted for research: the quality goals are the safety and provenance of models and data, reproducibility, model quality, resource use and interchangeability.

Experiments have their own Definition of Ready, meaning a clear question, a fixed evaluation method, clarified data rights and resource limits. The Definition of Done requires that the configuration, model version, data provenance and environment are documented, and failed attempts are kept too. Performance targets only come once there is a measured baseline.

Unlike in the other projects, nothing is merged automatically here. Work happens in weekly sprints, and at the end there is a review with teach-back, where I explain what I have learned myself and transfer it to a new task. Being technically complete and having understood something are deliberately treated as separate things, because one does not prove the other.

## Result

The repository now contains working instructions for the agents, the adopted quality baseline with its deviations and a research agenda. The actual research question is still open, and that is deliberate: it is meant to be chosen, rather than to emerge from the first available model. The first sprint sets the question, measures a local baseline with a runtime environment chosen via an ADR, and sets up initial checks in CI.

One part of the picture falls short: in sport, the rules apply for years. In halokline, they may change via ADR, just not during a running experiment.

**What I take away from this:** Experiments with language models need a Definition of Ready with a research question and evaluation method before the first run, otherwise the model decides the question. Reproducibility (model version, configuration, data provenance) and documented failures are the basis of any reliable statement, and teach-back separates completing something from understanding it.
