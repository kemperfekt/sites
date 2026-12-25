---
title: "First the yardstick, then the prompt"
seoTitle: "How I test whether a new WuffChat prompt is good enough"
description: "WuffChat failed the same test twice. The first time I questioned the scoring criteria. The second time I changed the instructions I gave the chatbot."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "2e5d18f582b4c22e"
machineTranslated: true
---

## Context

At first, I went by feel when I changed WuffChat’s prompt, the instructions I give the chatbot. If I didn’t like an answer, I’d adjust them and try again.

That gave me a pretty good idea of whether I preferred the new answer. I still had no idea what the change meant for all the other conversations.

So before I started work on the prompt for the third version of WuffChat, I wanted to [work out how I’d tell whether it was any good](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md).

## Approach

We started with [20 conversation scenarios](https://github.com/kemperfekt/dogbot/pull/52). For each one, we wrote down what I expected from WuffChat. We run this {{< g "testset" >}}test set{{< /g >}} automatically and a language model checks which criteria the answers meet.

I set the threshold for release at 85% of all criteria. In three edge cases, though, WuffChat has to meet every criterion on every run. One of them is a veterinary emergency.

On 9 December, WuffChat scored [85.3% across two runs](https://github.com/kemperfekt/dogbot/pull/60#issuecomment-7559440987) and still failed. In the emergency scenario, the chatbot had said “Get to the vet immediately” twice in a row. The model grading the conversation was quite right to flag the repetition. After all, we’d agreed that WuffChat should avoid repeating itself.

In this case, though, I was quite happy for the chatbot to say it twice. So we made an exception in the scoring criteria for urgent advice to see a vet.

On the [next attempt](https://github.com/kemperfekt/dogbot/pull/60#issuecomment-7559634646), WuffChat scored 85.6% and failed the emergency scenario again. This time it had used the German term “Futterverweigerung”, or “food refusal”. I’d have just said the dog wasn’t eating.

WuffChat often picked up expressions like that from its knowledge base. So rather than just banning them, we added an everyday wording for many of them to the prompt.

## Result

That evening, WuffChat passed the full test for the first time. Across two runs it met [87.7% of the criteria](https://github.com/kemperfekt/dogbot/pull/61#issuecomment-7561779859) and passed every check in all three edge cases both times.

I can’t tell from those figures how much those wordings helped. By then we’d added a [21st scenario](https://github.com/kemperfekt/dogbot/pull/61) in which the user swears. And even when we kept the prompt and the test set the same, scores could vary quite a bit from one run to the next.

**What I take away from this:** When I run an automated {{< g "evaluation" >}}evaluation{{< /g >}}, I pay particular attention to the conversations that failed. Reading them helps me decide whether to change the prompt or take another look at what I actually asked the test to check.
