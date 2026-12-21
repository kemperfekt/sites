---
title: "My judge was stricter than I was"
description: "How sampling showed that a LLM-as-a-Judge was judging too harshly, and why the quality gate now needs two runs."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
sourceHash: "7d08b3399653f931"
machineTranslated: true
---

## Context

Before I trust the figures from an {{< g "evaluation" >}}evaluation{{< /g >}}, I want to know whether the judge judges the way I do. WuffChat’s evaluation runs with a little over 20 scenarios: one model plays a dog owner, WuffChat replies, and a second, stronger model checks the conversation criterion by criterion. The pattern is called {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}, in other words a language model as judge. In gymnastics, judges are trained on sample routines before a competition so that a score means the same thing everywhere, and that was exactly what our judge was missing.

## Approach

First we had to be able to see the conversations at all, because the summary of a run in GitHub Actions could not be read via the interface. Since then, each run has also written the full report to the log.

I then manually assessed six sample cases in which the judge had marked a repetition. My verdict: only a sentence repeated almost word for word is a mistake; short phrases like “If you like” are not. With that rule, we reformulated the criterion in two steps.

## Result

The first attempt, “do not repeat any thought”, backfired and made the judge even stricter: 18 rather than 11 of the 20 conversations failed that criterion. Only when the criterion explicitly states what is allowed did the result rise from 83 to 93 per cent.

It also became clear that a single run can vary by several percentage points. The {{< g "quality-gate" >}}quality gate{{< /g >}}, in other words the 85 per cent threshold at which CI turns red, now therefore combines two runs, and borderline cases such as the emergency vet case must pass in every run. Every change to the {{< g "testset" >}}test set{{< /g >}} gets its own version number so that old and new figures are not mixed together.

One thing does not quite fit the picture: in gymnastics, several judges sit there and outliers cancel each other out. Our judge is a single model, which is why my sample checks are still needed even after calibration.

**What I take away from this:** a LLM-as-a-Judge must be calibrated against human samples before its numbers mean anything. Evaluation criteria should explicitly name what is allowed, not just what is forbidden. And because language models do not answer deterministically, a quality gate needs several runs rather than just one.
