---
title: "Can an AI assess a job by its title?"
description: "Why klarflux no longer lets the AI rate job adverts without any text: a ban in the prompt was not enough for the small model, so the code now enforces it, and a title triage with human in the loop decides."
date: 2026-12-19
publishDate: 2026-12-27T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "guardrails", "human-in-the-loop", "prompt", "triage"]
sourceHash: "372792d3c01684e8"
machineTranslated: true
---

## Context

klarflux finds job adverts and lets an AI judge whether the role is right for me. But some sources only provide the title, such as email alerts from job boards, and klarflux does not always find the text of the advert. A week of log files showed that the AI still rated such jobs and filtered out many of them, including roles that, according to my search profile, would have been a good fit.

That is like judging a book by its cover. The prompt explicitly forbade that: from the title alone, the AI was not supposed to infer any requirements. The small model just did not stick to it.

## Approach

First, we did not look for the error in the prompt, but in how the work was split up. In klarflux, the rule is that fixed processes belong in the code and prompts only provide the judgement. Whether an advert has text is not a judgement call, so the code now decides: a job without text never gets a rating from the AI.

Because that changes behaviour I see as a user, we first updated the specification, and I approved it. After that, a job without text first goes through the fixed rules, such as location, seniority and exclusion criteria. What remains then goes into a daily title triage, where I decide myself. The choices are the same as on the cards for normal jobs: filter out, ask first, or apply. Every decision is saved, and klarflux suggests recurring patterns as a new fixed rule once a month.

Once, we also brought back into triage all jobs from the last 14 days that had only been rated by title.

## Outcome

A new metric in the log now counts jobs that were rated without text. Its target is zero, and any other value counts as a run error. The AI no longer filters out a job on the basis of its title alone, and I decide on the edge cases.

Often, klarflux cannot find the text of the advert. So it keeps trying to find it, and only when it succeeds may the AI judge.

What I take from this: a ban in the prompt is a request, not a guarantee, especially with small models. Guardrails belong in the code, and where the information for a judgement is missing, human in the loop with saved decisions is the better approach, because over time that turns into fixed rules.
