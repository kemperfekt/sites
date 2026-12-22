---
title: "Can an AI judge a role from its title?"
description: "Why klarflux no longer lets the AI assess job adverts without text: a ban in the prompt was not followed by the small model, so now the code enforces it, and a title triage with human in the loop decides."
date: 2026-12-19
publishDate: 2026-12-27T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "guardrails", "human-in-the-loop", "prompt", "triage"]
sourceHash: "39840eea5a349137"
machineTranslated: true
---

## Context

klarflux finds job adverts and lets an AI assess whether the role suits me. But some sources only provide the title, such as email alerts from job boards, and klarflux does not always find the advert text. A week of run logs showed that the AI still judged such roles and filtered out many of them, including roles that, according to my search profile, fit well.

It is like judging a book by its cover. The prompt even forbade this explicitly: from the title alone, the AI was not supposed to infer any requirements. The small model simply did not stick to that.

## Approach

We did not look for the error in the prompt, but in how the work was split up. At klarflux, the principle is that fixed workflows belong in the code and prompts only provide the judgement. Whether an advert has text is not a judgement call, so the code now decides: a role without text never gets an assessment from the AI.

Because that changes behaviour I can see as a user, we first updated the specification, and I approved it. Since then, a role without text first goes through the fixed rules, such as location, experience level and exclusion criteria. What is left then lands in a daily title triage, where I decide myself. The options are the same as on the cards for normal roles: reject, ask first, or apply. Every decision is saved, and klarflux suggests recurring patterns once a month as a new fixed rule, which only takes effect after my approval.

As a one-off, we also brought back into triage all roles from the last 14 days that had only been assessed from the title.

## Result

A new metric in the run log counts roles that were assessed without text. Its target is zero, and any other value counts as an error in the run. The AI no longer rejects a role solely on the basis of its title, and I decide on the remaining roles without text.

Often klarflux cannot find the text of the advert. So it keeps trying to find it, and only when it succeeds is the AI allowed to make a judgement.

**What I take from this:** A ban in the prompt is a request, not a guarantee, especially with small models. Guardrails belong in the code, and where the information for a judgement is missing, human in the loop with saved decisions is the better path, because over time this turns into fixed rules.
