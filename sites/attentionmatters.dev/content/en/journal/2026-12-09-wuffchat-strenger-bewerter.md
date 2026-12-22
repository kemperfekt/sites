---
title: "My evaluator was stricter than I was"
description: "How spot checks showed that an LLM-as-a-Judge judged too strictly, and why the Quality Gate combines two runs for full measurements."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
sourceHash: "0c848b3f986b6871"
machineTranslated: true
---

## Context

Before I trust the numbers from an {{< g "evaluation" >}}evaluation{{< /g >}}, I want to know whether the evaluator judges the same way I do. The evaluation of WuffChat runs with a little over 20 scenarios: one model plays a dog owner, WuffChat replies, and a second, stronger model checks the conversation criterion by criterion. The pattern is called {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}, in other words a language model as judge. In gymnastics, judges are trained on example routines before a competition so that a score means the same thing everywhere, and that was exactly what our evaluator lacked.

## Approach

First we had to be able to see the conversations at all, because the summary of a run in GitHub Actions could not be read through the API. Since then, each run has written the full report to the log as well.

Then I assessed six cases myself as a spot check, in which the evaluator had flagged a repetition. My verdict: only a nearly verbatim repeated sentence is an error; short phrases such as “If you like” are not. With that rule, we reworded the criterion in two steps.

## Result

The first attempt, “do not repeat any thought”, backfired and made the evaluator even stricter: 18 rather than 11 of the 20 conversations failed that criterion. Only when the criterion explicitly names what is allowed did the result rise from 83 to 93 per cent, in one run each. What improved was the measurement, not WuffChat.

It also became clear that a single run fluctuates by several percentage points. The {{< g "quality-gate" >}}Quality Gate{{< /g >}}, that is, the threshold of 85 per cent at which CI turns red, therefore combines two runs for full measurements, and edge cases such as the emergency for the vet must pass in every run. Every change to the {{< g "testset" >}}test set{{< /g >}} gets its own version number so that old and new numbers are not mixed.

Our evaluator is a single model, so my spot checks are still needed even after calibration.

**What I take from this:** An LLM-as-a-Judge has to be calibrated against human spot checks before its numbers mean anything. Evaluation criteria should explicitly say what is allowed, not just what is forbidden. And because language models do not answer deterministically, a Quality Gate needs several runs rather than a single one.
