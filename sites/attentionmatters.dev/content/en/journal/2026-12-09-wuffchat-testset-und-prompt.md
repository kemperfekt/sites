---
title: "First the yardstick, then the prompt"
description: "How a test set with a quality gate raised WuffChat's system prompt from 64 to 87.7 per cent."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "94df32400f693417"
machineTranslated: true
---

## Context

If you improve a prompt by instinct, you mostly improve your instinct. In V2, I judged prompt changes in exactly that way. A tailor measures first and cuts second, and that order was missing here. For V3, [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) therefore states that a {{< g "testset" >}}test set{{< /g >}} is the yardstick: at least 85 per cent of the criteria met, and three edge cases must always pass.

## Approach

First came the test set with 20 scenarios: twelve owners with a specific problem, three people without a dog, two about the course of the conversation, and three edge cases. The edge cases are someone trying to pull WuffChat out of role, a question unrelated to dogs, and an emergency for the vet. There are also five general criteria, such as using the first person from the dog's point of view and no technical jargon.

Only then did we write the system prompt, deliberately against the errors that the prompt from the {{< g "spike" >}}spike{{< /g >}} had shown in the measurement. The most common error remained technical jargon, because WuffChat adopted terms like "long lead" or "refusal to eat" from the knowledge base. Instead of a long blacklist, the prompt therefore got a translation list in everyday language, and the test set got a scenario in which the human swears.

## Result

With the prompt from the spike, the small trial run came in at 64 per cent. With the translation list, WuffChat passed the {{< g "quality-gate" >}}quality gate{{< /g >}} for the first time on the evening of 9 December, with 87.7 per cent across two full runs and all edge cases passing in both runs. Since then, every change to the prompt or knowledge starts an automatic measurement before it is merged.

There is one place where the tailor image falls short: a person's measurements hardly change. A test set, by contrast, grows with every new error, and so each version carries a version number.

**What I take away from this:** A test set with clear evaluation criteria belongs before prompt development, otherwise the {{< g "evaluation" >}}evaluation{{< /g >}} only measures your own gut feeling. Positive instructions, in this case a translation list, often work better in prompt engineering than prohibitions.
