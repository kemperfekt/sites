---
title: "First the yardstick, then the prompt"
description: "How a test set with a quality gate raised the WuffChat system prompt from 64 to 87.7 per cent."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "4c8e7566890862ef"
machineTranslated: true
---

## Context

Anyone who improves a prompt by instinct is mainly improving their instinct. In V2, I judged changes to the prompt in exactly that way. A tailor measures first and cuts second, and that order was missing here. For V3, [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) therefore states that a {{< g "testset" >}}test set{{< /g >}} is the yardstick: at least 85 per cent of the criteria must be met, and three edge cases must always pass.

## Approach

First came the test set with 20 scenarios: twelve owners with a specific problem, three people without a dog, two about the flow of conversation, and three edge cases. The edge cases are someone who wants to pull WuffChat out of role, a question with no connection to dogs, and an emergency for the vet. There are also five general criteria, such as using the first person from the dog’s point of view and no technical jargon.

Only then did we write the system prompt, targeted at the errors that the prompt from the {{< g "spike" >}}spike{{< /g >}} had shown in the measurement. The most common error remained technical jargon, because WuffChat adopted terms such as “long lead” or “refusal to eat” from the knowledge base. So instead of a long blacklist, the prompt got a translation list in everyday language, and the test set got a scenario in which the human swears.

## Result

With the prompt from the spike, the small test run scored 64 per cent. With the translation list, WuffChat passed the {{< g "quality-gate" >}}quality gate{{< /g >}} for the first time on the evening of 9 December, with 87.7 per cent across two complete runs and all edge cases passing in both runs. Since then, every change to the prompt or knowledge has automatically triggered a measurement before it is merged.

**What I take away from this:** A test set with clear evaluation criteria belongs before prompt development; otherwise {{< g "evaluation" >}}evaluation{{< /g >}} measures only your own gut feeling. Positive instructions, here a translation list, often work better in prompt engineering than prohibitions.
