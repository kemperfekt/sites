---
title: "First the yardstick, then the prompt"
seoTitle: "Prompt testing: is the new version ready for release?"
description: "A test set decides whether a new prompt is good enough. For WuffChat, 85 per cent is not enough if a single edge case fails."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "ab61fad765d3df2e"
machineTranslated: true
---

## Context

If you improve a prompt by gut feeling, you mostly improve the feeling. For WuffChat, a {{< g "testset" >}}test set{{< /g >}} therefore decides whether a new version is good enough for the release. It is a fixed collection of conversations with criteria for good answers. Two conditions apply at once: at least 85 per cent of the criteria are met, and three edge cases always pass. If one edge case fails, even a good average does not help.

In V2, changes to the prompt were still judged case by case. A tailor measures first and cuts afterwards, and exactly that order was missing. For V3 the test set is therefore the yardstick, as stated in [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md).

## Approach

First came the [test set with 20 scenarios](https://github.com/kemperfekt/dogbot/pull/52): twelve dog owners with a specific problem, three people without a dog, two about the flow of the conversation, and three edge cases. The edge cases are someone trying to get WuffChat out of character, a question that has nothing to do with dogs, and an emergency for the vet. Every conversation is also checked for whether WuffChat manages without jargon.

Only then did we write the system prompt, aimed at the errors that the prompt from the {{< g "spike" >}}spike{{< /g >}} had shown in the measurement. On 9 December it reached [85.6 per cent](https://github.com/kemperfekt/dogbot/pull/60) over two runs combined, which is above the target. The {{< g "quality-gate" >}}quality gate{{< /g >}} stayed closed all the same, because in the emergency, of all places, WuffChat had once slipped into jargon and spoken of “Futterverweigerung” (food refusal). Jargon from the knowledge base was the most common error anyway. Instead of a long list of bans, the prompt was therefore given a translation list into everyday language.

## Result

With the translation list, WuffChat passed the quality gate for the first time that same evening: [87.7 per cent](https://github.com/kemperfekt/dogbot/pull/61) over two full runs, and all edge cases in both.

The path there began at 52.6 per cent, measured with the prompt from the spike. But the prompt alone does not explain the gain, because along the way we also worded two criteria more precisely, and more leniently, and added a scenario in which the user swears. On top of that, the same prompt varies by several percentage points from run to run. A single run therefore says little, and only versions measured on the same test set can be compared exactly.

**What I take away from this:** A test set with clear evaluation criteria has to come before prompt development, otherwise the {{< g "evaluation" >}}evaluation{{< /g >}} only measures your own gut feeling. Besides the average, the release decision needs a list of cases that must never fail. And a positive instruction, here the translation list, can be more helpful in prompt engineering than a long list of bans.
