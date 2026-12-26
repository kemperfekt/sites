---
title: "First the yardstick, then the prompt"
seoTitle: "How I test whether a new WuffChat prompt is good enough"
description: "WuffChat failed the same test twice. The first time, we adjusted the scoring criteria. The second time, we changed the chatbot’s instructions."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
sourceHash: "6301657f749e5d30"
machineTranslated: true
---

## Context

In the second version of WuffChat, improvements were judged case by case. There was no fixed yardstick yet.

A single answer gives you a pretty good idea of whether a change to the prompt, the instructions for the chatbot, has helped. It doesn’t tell you what the change means for all the other conversations.

So before work started on the prompt for the third version, I decided [how we’d be able to tell whether it was any good](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md).

## Approach

We started with [20 conversation scenarios](https://github.com/attentionmatters-dev/dogbot/pull/52). For each one, we wrote down what makes a good answer. We run this {{< g "testset" >}}test set{{< /g >}} automatically and a language model checks which criteria the answers meet.

I set the threshold for release at 85% of all criteria. In three edge cases, though, WuffChat has to meet every criterion on every run. One of them is a veterinary emergency.

On 9 December, WuffChat scored [85.3% across two runs](https://github.com/attentionmatters-dev/dogbot/pull/60#issuecomment-7559440987) and still failed. In the emergency scenario, the chatbot had said “Get to the vet immediately” twice in a row. The model grading the conversation was quite right to flag the repetition. After all, we’d agreed that WuffChat should avoid repeating itself.

In an emergency, though, there’s nothing wrong with saying it twice. So we made an exception in the scoring criteria for urgent advice to see a vet.

On the [next attempt](https://github.com/attentionmatters-dev/dogbot/pull/60#issuecomment-7559634646), WuffChat scored 85.6% and failed the emergency scenario again. This time it had used the German term “Futterverweigerung”, or “food refusal”. Put more simply: the dog isn’t eating.

WuffChat often picked up expressions like that from its knowledge base. So rather than just banning them, we added an everyday wording for many of them to the prompt.

## Result

That evening, WuffChat passed the full test for the first time. Across two runs it met [87.7% of the criteria](https://github.com/attentionmatters-dev/dogbot/pull/61#issuecomment-7561779859) and passed every check in all three edge cases both times.

I can’t tell from those figures how much those wordings helped. By then we’d added a [21st scenario](https://github.com/attentionmatters-dev/dogbot/pull/61) in which the user swears. And even when we kept the prompt and the test set the same, scores could vary quite a bit from one run to the next.

**What I take away from this:** In an automated {{< g "evaluation" >}}evaluation{{< /g >}}, the percentage alone doesn’t tell you what to do next. The conversations that failed do: sometimes the prompt has to change, and sometimes the test criterion isn’t precise enough.
