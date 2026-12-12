---
title: "halokline starts with rules instead of a model"
date: 2026-12-10
draft: false
projects: ["halokline"]
tags: ["halokline", "research", "llm", "governance", "learning"]
sourceHash: "f8d2e03d51e32fd5"
machineTranslated: true
---

halokline is my research project on language models: how to choose them, run them locally,
adapt them, evaluate them and integrate them into applications. Since 10 December, the
rules have been in the repository, quite deliberately before the first experiment.

## Context

From my other projects, I have learned that rules which are not in the repository from the
start have to be added later at great effort. A research project adds something else: results
are only worth anything if they can be repeated and understood. And there is the temptation
to start with a quick benchmark and draw conclusions from it that the experiment does not
actually support. For now, work is being done on existing hardware, an Apple M1 with 16 GB
of memory, without any new paid resources.

## Approach

halokline takes over the common quality basis from my projects, but adapted for research.
The quality goals are therefore different from those for an application: safety and origin
of models and data, reproducibility, model quality, resource use such as response time and
memory, and interchangeability. Experiments have their own Definition of Ready, meaning the
conditions before work begins: a clear question, a pre-defined evaluation method, data
rights and resource limits. And a separate Definition of Done: configuration, model
version, data provenance and environment are documented, and even failed attempts are
retained. Performance targets are only defined once a measured baseline exists, and local
experiments alone are not used to infer production readiness.

Unlike with the other projects, nothing is merged automatically here; every change needs
my approval. Work happens in weekly sprints with a backlog in GitHub issues, and at the
end of each sprint there is a review with an architecture discussion and a teach-back,
where I explain what I have learned myself and transfer it to a new task. Whether I have
technically finished something and whether I have understood it are deliberately treated as
separate things, because one does not prove the other.

## Result

The repository now contains working instructions for the agents, the process, the adopted
quality basis with its deviations, the quality goals and a research agenda. To be honest,
the research question itself is still open, and that is intentional: it is chosen together,
rather than emerging from the first available model. For the first sprint, there are three
things to do: define the question, measure an initial local baseline with a runtime
environment chosen via an ADR, and set up the first quality checks in CI.
