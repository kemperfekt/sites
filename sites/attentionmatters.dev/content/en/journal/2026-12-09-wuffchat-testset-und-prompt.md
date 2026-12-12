---
title: "First the test set, then the prompt"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "c4a536a59db8d182"
machineTranslated: true
---

## Context

In V2 I judged changes to the prompt by instinct. For V3, [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) says that a test set is the benchmark: at least 85 per cent of the criteria met, and three edge cases must always pass.

## Approach

First came the test set with 20 scenarios: twelve dog owners with a specific problem, three people without a dog, two about the course of the conversation, and three edge cases, namely someone trying to pull WuffChat out of character, a question with no reference to dogs, and an emergency for the vet. In addition, there are five general criteria, such as first person from the dog’s point of view, no technical jargon, and no repetitions.

Then came the system prompt, aimed specifically at the errors the prompt from the spike had shown in the measurement. The most common error left afterwards was technical jargon, because WuffChat had taken terms such as “long line lead” or “refusal to eat” from the knowledge base. Instead of a long list of bans, the prompt therefore got a translation list in everyday language. I also added a scenario in which the human swears.

## Result

With the prompt from the spike, the small test run came in at 64 per cent. With the translation list, WuffChat passed the quality gate for the first time on the evening of 9 December, with 87.7 per cent across two complete runs and all edge cases in both runs. Together, the runs cost about 1.46 dollars. Since then, every change to the prompt or knowledge automatically triggers a measurement before it is merged.
