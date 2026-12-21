---
title: "My judge was stricter than I was"
description: "How sampling showed that an LLM-as-a-Judge was judging too harshly, and why the quality gate now needs two runs."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
sourceHash: "930080ad77689b23"
machineTranslated: true
---

## Context

Before I trust the figures from an evaluation, I want to know whether the judge is judging in the same way I would. The evaluation of WuffChat runs with a good 20 scenarios: one model plays a dog owner, WuffChat replies, and a second, stronger model checks the conversation criterion by criterion. This pattern is called LLM-as-a-Judge, in other words a language model as judge. In gymnastics, judges are trained on example routines before a competition so that a score means the same thing everywhere, and that was exactly what our judge lacked.

## Approach

First, we had to be able to see the conversations at all, because the summary of a run in GitHub Actions was not readable through the interface. Since then, each run has also written the full report to the log.

Then I manually scored six sample cases in which the judge had complained about repetition. My verdict: only a sentence repeated almost word for word is an error; short phrases like “If you like” are not. With that as guidance, we rewrote the criterion in two steps.

## Result

The first attempt, “do not repeat any thought”, backfired and made the judge even stricter: 18 rather than 11 of the 20 conversations failed on that criterion. Only when the criterion explicitly named what is allowed did the result rise from 83 to 93 per cent.

It also became clear that a single run can vary by several percentage points. The quality gate, that is the threshold of 85 per cent at which CI turns red, now therefore combines two runs, and the edge cases such as the emergency vet case must pass in every run. Every change to the test set gets its own version number, so old and new figures are not mixed together.

There is one place where the comparison falls short: in gymnastics, there are several judges, and outliers even each other out. Our judge is a single model, and that is why my samples are still needed even after calibration.

**What I take from this:** An LLM-as-a-Judge has to be calibrated against human samples before its numbers mean anything. Evaluation criteria should explicitly say what is allowed, not only what is forbidden. And because language models do not answer deterministically, a quality gate needs several runs rather than just one.
