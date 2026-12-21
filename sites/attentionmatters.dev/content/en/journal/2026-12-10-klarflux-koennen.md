---
title: "Not just wanting, but being able to"
description: "How klarflux now also checks skills when matching a job, with a short competence profile in the prompt and a rule in the code."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
sourceHash: "49a7f309641e20ff"
machineTranslated: true
---

## Context

A job that sounds good is not yet a job I can do. A good mountain guide therefore does not only ask which tour someone wants to take, but also about fitness and equipment. Until 10 December, the matching check in klarflux mainly asked whether I wanted a role. When reviewing the shortlist, I therefore looked at why I rejected jobs that had been judged a fit. Most often, they lacked experience that the job absolutely requires, and jobs that were considered a fit only on the basis of their title were the ones I kept least often. So the check was too generous in two places.

## Approach

The obvious thing would have been to give the model my complete experience inventory. But that is around 70,000 characters per call, full of details that do not matter for this question. Instead, we created a short profile in my profile, just as a mountain guide would ask about before the tour, in three groups: what I can do, what I am currently building, and what I am missing. I checked and approved it myself, and it lives only in the profile, not in the repository.

If an advert requires something essential and central that I am missing, the job does not fit. Desirable or learnable things, by contrast, never rule it out, and the model does not draw any conclusions from words like “Senior” or “Lead” alone. The fact that a title alone is never enough for “fits” is a rule and not an assessment, which is why the code enforces it as well: if “fits” comes back without advert text, the code turns it into “unsure”. The decision is set out in ADR-0033, because it replaces the previous, deliberately generous approach.

## Result

The test set was deliberately expanded to include jobs with missing mandatory requirements and jobs with only desirable requirements. In ten runs, the new prompt did not lose any suitable jobs, and the {{< g "quality-gate" >}}Quality Gate{{< /g >}} now measures against this new baseline. Open jobs were then reassessed once. The shortlist is now closer to what I can realistically get.

In one respect, the mountain guide comparison falls short: the guide sees their group in front of them. The model knows me only from the short profile, which I have checked and approved myself.

**What I take away from this:** A short, curated competence profile in the prompt works better than the whole experience inventory, because Context Engineering sharpens the question instead of diluting it. What is a fixed rule belongs as a guardrail in the code, not only in the prompt, and every prompt change needs extended test cases and a new baseline.
