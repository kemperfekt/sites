---
title: "First the rules, then the model"
description: "Why the halokline research project on local language models starts with Definition of Ready, reproducibility and teach-back instead of a benchmark."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["halokline"]
tags: ["halokline", "forschung", "llm", "governance", "lernen"]
sourceHash: "bfeb60224f935d19"
machineTranslated: true
---

## Context

A model is quickly started. But which question does the experiment answer, and how do I recognise whether the answer is right? In sport, the rules are therefore fixed before kick-off; otherwise the winner is whoever changes them during the match. halokline is my research project on language models: how to choose them, run them locally, adapt them, evaluate them and integrate them into applications. From my other projects I knew that rules that are not in the repository from the start are tedious to add later. In research, there is also the fact that results are only worth something if they can be repeated. Work will first be done on existing hardware, an Apple M1 with 16 GB of memory.

## Approach

So on 10 December we wrote the rules before the first experiment. halokline takes over the shared quality baseline from my projects, adapted for research: the quality goals are the security and provenance of models and data, reproducibility, model quality, resource use and interchangeability.

Experiments have their own Definition of Ready, that is, a clear question, a predefined evaluation method, clarified data rights and resource limits. The Definition of Done requires that the configuration, model version, data provenance and environment are documented, and even failed attempts are kept. Performance goals only come once there is a measured baseline.

Unlike in fruehlux, nothing is merged automatically here. Work happens in weekly sprints, and at the end there is a review with teach-back, where I explain what I have learned myself and transfer it to a new task. Being technically finished and being understood are consciously treated as separate things, because one does not prove the other.

## Result

The repository now contains working instructions for the agents, the adopted quality baseline with its deviations, and a research agenda. The actual research question is still open, and that is intentional: it should be chosen, not emerge from the first available model. The first sprint is meant to define the question, measure a local baseline with a runtime environment chosen by {{< g "adr" >}}ADR{{< /g >}}, and set up initial checks in CI.

**What I take away from this:** experiments with language models need a Definition of Ready with a research question and evaluation method before the first run, otherwise the model determines the question. Reproducibility (model version, configuration, data provenance) and documented failures are the basis of any sound claim, and teach-back separates finishing from understanding.
