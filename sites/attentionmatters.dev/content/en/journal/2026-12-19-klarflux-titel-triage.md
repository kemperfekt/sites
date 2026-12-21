---
title: "Can an AI judge a role by its title?"
description: "Why klarflux no longer lets the AI assess job ads without text: a ban in the prompt was not followed by the small model, so the code now enforces it, and a title triage with human in the loop makes the decision."
date: 2026-12-19
publishDate: 2026-12-27T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "guardrails", "human-in-the-loop", "prompt", "triage"]
sourceHash: "37c9a2749c815431"
machineTranslated: true
---

## Context

klarflux finds job ads and lets an AI assess whether the role is a good fit for me. But some sources only provide the title, for example e-mail alerts from job boards, and klarflux does not always find the text of the ad. A week of logs showed that the AI still assessed such roles and filtered many of them out, including roles that, according to my search profile, would have been a good match.

It is like judging a book by its cover. The prompt even banned that explicitly: the AI was not to infer requirements from the title alone. The small model simply did not stick to it.

## Approach

First, we did not look for the error in the prompt, but in how the work was split up. In klarflux, the principle is that fixed processes belong in code and prompts only provide the judgement. Whether an ad has text is not a judgement question, and so the code now decides: a role without text never gets an AI assessment.

Because this changes behaviour that I see as a user, we first adjusted the specification, and I approved it. After that, a role without text first runs through the fixed rules, such as location, seniority and exclusion criteria. What remains goes into a daily title triage, where I decide myself. The choice is the same as on the cards for normal roles: filter out, ask first, or apply. Every decision is saved, and klarflux suggests recurring patterns as a new fixed rule once a month.

As a one-off, we also brought back into triage all roles from the last 14 days that had only been assessed by title.

## Result

A new metric in the log counts roles that were assessed without text. Its target is zero, and any other value counts as an error in the run. The AI therefore no longer filters out any role on the basis of its title alone, and I decide on the edge cases.

The book comparison falls short in one respect: if you are in a library, you can open the book. klarflux often has no text it could open. That is why it still tries to find the text, and only once it succeeds may the AI make a judgement.

What I take from this: a ban in the prompt is a request, not a guarantee, especially with small models. Guardrails belong in code, and where the information for a judgement is missing, human in the loop with saved decisions is the better path, because over time that turns into fixed rules.
