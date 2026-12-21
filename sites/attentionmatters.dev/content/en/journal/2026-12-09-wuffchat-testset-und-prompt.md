---
title: "First the benchmark, then the prompt"
description: "How a test set with a quality gate pushed the WuffChat system prompt from 64 to 87.7 per cent."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "a083c9ca2f1914ad"
machineTranslated: true
---

## Context

If you improve a prompt by feel, you mostly improve your feeling. In V2, I judged changes to the prompt in exactly that way. A tailor first takes measurements and then cuts, and that order was precisely what was missing. For V3, [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) therefore states that a test set is the benchmark: at least 85 per cent of the criteria met, and three edge cases must always pass.

## Approach

First came the test set with 20 scenarios: twelve owners with a concrete problem, three people without a dog, two about the conversation flow, and three edge cases. The edge cases are someone trying to pull WuffChat out of role, a question unrelated to dogs, and an emergency for the vet. There are also five general criteria, such as using the first person from the dog’s point of view and no jargon.

Only then did we write the system prompt, aimed specifically at the errors the prompt from the spike had shown in the measurement. The most common error remained jargon, because WuffChat picked up terms like “long line” or “food refusal” from the knowledge base. So instead of a long list of bans, the prompt got a translation list in everyday language, and the test set got a scenario in which the human swears.

## Result

With the prompt from the spike, the small test run came out at 64 per cent. With the translation list, WuffChat passed the quality gate for the first time on the evening of 9 December, with 87.7 per cent across two complete runs and all edge cases passing in both runs. Since then, every change to the prompt or knowledge starts an automatic measurement before it is merged.

In one respect, the tailoring image falls short: a person’s measurements hardly change. A test set, by contrast, grows with every new error, and that is why every version has a version number.

**What I take from this:** A test set with clear evaluation criteria belongs before prompt development; otherwise, the evaluation only measures your own gut feeling. Positive instructions, here a translation list, often work better in prompt engineering than bans.
