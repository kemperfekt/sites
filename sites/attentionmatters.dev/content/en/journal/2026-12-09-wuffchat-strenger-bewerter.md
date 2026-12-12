---
title: "My evaluator was stricter than I was"
description: "How spot checks showed that an LLM-as-a-Judge was judging too strictly, and why the quality gate now needs two runs."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
sourceHash: "cc80141ef1c80969"
machineTranslated: true
---

## Context

Before I trust the numbers from an evaluation, I want to know whether the evaluator judges the same way I do. WuffChat’s evaluation runs with a good 20 scenarios: one model plays a dog owner, WuffChat replies, and a second, stronger model checks the conversation criterion by criterion. This pattern is called LLM-as-a-Judge, in other words a language model as a judge.

## Approach

First we had to be able to see the conversations at all, because the summary of a run in GitHub Actions was not readable through the interface. Since then, each run writes the full report to the log as well.

Then I manually assessed six sample cases in which the evaluator had flagged a repetition. My judgement: only a sentence repeated almost word for word is a mistake; short phrases like “If you like” are not. With that in mind, we reformulated the criterion in two steps.

## Result

The first attempt, “do not repeat any thought”, backfired and made the evaluator even stricter: 18 instead of 11 out of 20 conversations failed that criterion. Only when the criterion explicitly says what is allowed did the result rise from 83 to 93 per cent.

It also became clear that a single run can vary by several percentage points. The quality gate, that is the threshold of 85 per cent at which CI turns red, now combines two runs, and borderline cases such as the emergency for the vet must pass in each run. Every change to the test set gets its own version number so that old and new figures are not mixed together.

**What I take from this:** An LLM-as-a-Judge has to be calibrated against human spot checks before its numbers mean anything. Evaluation criteria should explicitly say what is allowed, not just what is forbidden. And because language models do not answer deterministically, a quality gate needs several runs rather than just one.
