---
title: "My evaluator was stricter than I was"
description: "How spot checks showed that an LLM-as-a-Judge was judging too strictly, and why the quality gate now needs two runs."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
sourceHash: "b1d4aeb9e2acdec5"
machineTranslated: true
---

## Context

Before I trust the numbers from an {{< g "evaluation" >}}evaluation{{< /g >}}, I want to know whether the evaluator judges things the way I do. WuffChat’s evaluation runs through a little over 20 scenarios: one model plays a dog owner, WuffChat replies, and a second, stronger model checks the conversation criterion by criterion. This pattern is called {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}, in other words a language model as judge. In gymnastics, judges are trained on example routines before a competition so that a score means the same thing everywhere, and that was exactly what our evaluator was missing.

## Approach

First, we had to be able to see the conversations at all, because the summary of a run in GitHub Actions was not readable via the interface. Since then, every run also writes the full report to the log.

I then spot-checked six cases myself where the evaluator had flagged a repetition. My judgement: only a sentence repeated almost word for word is an error; short phrases like “If you like” are not. With that rule in mind, we rewrote the criterion in two steps.

## Result

The first attempt, “do not repeat any thought”, backfired and made the evaluator even stricter: 18 instead of 11 out of 20 conversations failed that criterion. Only when the criterion explicitly named what is allowed did the result rise from 83 to 93 per cent.

It also turned out that a single run can vary by several percentage points. The {{< g "quality-gate" >}}quality gate{{< /g >}}, in other words the 85 per cent threshold at which the CI turns red, now therefore combines two runs, and the edge cases such as the emergency vet case must pass in every run. Every change to the {{< g "testset" >}}test set{{< /g >}} gets its own version number so that old and new figures are not mixed up.

Our evaluator is a single model, so my spot checks are still necessary even after calibration.

**What I take from this:** an LLM-as-a-Judge has to be calibrated against human spot checks before its numbers mean anything. Evaluation criteria should explicitly say what is allowed, not just what is forbidden. And because language models do not answer deterministically, a quality gate needs several runs rather than just one.
