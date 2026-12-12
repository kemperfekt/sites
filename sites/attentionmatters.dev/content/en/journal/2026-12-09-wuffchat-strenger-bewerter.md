---
title: "My evaluator was stricter than I was"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
sourceHash: "0ae3b0f1c9a32887"
machineTranslated: true
---

## Context

Whether WuffChat responds well is measured by an evaluation with a good 20 scenarios. One model plays a dog owner, WuffChat replies, and a second, stronger model checks the conversation criterion by criterion. The pattern is called “LLM as a Judge”, in other words a language model as judge. Before I trusted the numbers, though, I wanted to know whether the judge would rule the same way I would.

## Approach

First we had to be able to see the conversations at all, because the summary of a run in GitHub Actions could not be read through the interface. Since then, every run has written the full report to the log as well. Then, as a sample, I assessed six typical cases myself in which the evaluator had criticised a repetition. My judgement was: only a sentence repeated almost word for word is an error; short phrases like “If you like” are not. With that guideline, we rewrote the criterion in two steps.

## Result

The first attempt, “do not repeat any thought”, made the evaluator even stricter: 18 instead of 11 out of 20 conversations failed this criterion. Only when the criterion explicitly names what is allowed did the result rise from 83 to 93 per cent. It also turned out that a single run can vary by several percentage points. That is why the quality gate, in other words the 85 per cent threshold at which CI turns red, now combines two runs, and borderline cases like the emergency for the vet must pass in every run. Every change to the test set gets its own version number so that old and new figures are not mixed together.
