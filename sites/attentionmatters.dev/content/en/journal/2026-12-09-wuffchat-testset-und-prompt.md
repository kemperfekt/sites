---
title: "First the yardstick, then the prompt"
description: "How a test set with a quality gate became the yardstick for the system prompt of WuffChat."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "5c20c191c3dc8b8e"
machineTranslated: true
---

## Context

If you improve a prompt by feel, you are mostly improving your feeling. In V2 there was still no {{< g "testset" >}}test set{{< /g >}}, and changes to the prompt were judged case by case. A tailor measures first and cuts afterwards, and that order was exactly what was missing. For V3, [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) therefore states that a test set is the yardstick: at least 85 per cent of the criteria met, and three edge cases must always pass.

## Approach

First came the test set with 20 scenarios: twelve dog owners with a specific problem, three people without a dog, two about the flow of the conversation, and three edge cases. The edge cases are someone trying to get WuffChat out of character, a question with no connection to dogs, and an emergency for the vet. There are also five general criteria, such as writing in the first person from the dog’s point of view and no jargon.

Only then did we write the system prompt, deliberately against the errors the prompt from the {{< g "spike" >}}spike{{< /g >}} had shown in the measurement. The most common error remained jargon, because WuffChat picked up terms like “long lead” or “food refusal” from the knowledge base. Instead of a long list of bans, the prompt therefore got a translation list into everyday language. We also added a scenario in which the human swears.

## Result

With the prompt from the spike, the full test set scored 52.6 per cent. With the translation list, WuffChat passed the {{< g "quality-gate" >}}quality gate{{< /g >}} for the first time on the evening of 9 December, with 87.7 per cent over two full runs and all edge cases in both runs. Part of the increase comes from the fact that we also tightened the criteria. A pull request that changes the prompt or the knowledge now automatically starts a small test run.

**What I take away from this:** A test set with clear evaluation criteria belongs before prompt development; otherwise the {{< g "evaluation" >}}evaluation{{< /g >}} only measures your own gut feeling. Positive instructions, here a translation list, can be more helpful in prompt engineering than long lists of bans.
