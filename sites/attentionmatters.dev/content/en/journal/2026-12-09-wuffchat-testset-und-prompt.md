---
title: "First the yardstick, then the prompt"
description: "How a test set with a quality gate raised WuffChat’s system prompt from 64 to 87.7 per cent."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "8679c542695193fc"
machineTranslated: true
---

## Context

If you improve a prompt by instinct, you mainly improve your instinct. In V2, I judged prompt changes in exactly that way. For V3, [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) therefore states that a test set is the yardstick: at least 85 per cent of the criteria must be met, and three edge cases must always pass.

## Approach

First came the test set with 20 scenarios: twelve owners with a specific problem, three people without a dog, two about the flow of the conversation, and three edge cases. The edge cases are someone trying to make WuffChat break character, a question with no connection to dogs, and an emergency for the vet. There are also five general criteria, such as using the first person from the dog’s point of view and no technical jargon.

Only then did we write the system prompt, deliberately against the errors that the prompt from the spike had shown in the measurement. The most common error remained technical jargon, because WuffChat picked up terms like “long lead” or “refusal to eat” from the knowledge base. So instead of a long list of bans, the prompt got a translation list into everyday language, and the test set got a scenario in which the person swears.

## Result

With the prompt from the spike, the small test run came in at 64 per cent. With the translation list, WuffChat passed the quality gate for the first time on the evening of 9 December, with 87.7 per cent over two full runs and all edge cases in both runs. Both runs together cost about 1.46 dollars. Since then, every change to the prompt or knowledge has automatically triggered a measurement before it is merged.

**What I take from this:** A test set with clear evaluation criteria belongs before prompt development; otherwise, the evaluation only measures one’s own gut feeling. Positive instructions, here a translation list, often work better than bans in prompt engineering.
