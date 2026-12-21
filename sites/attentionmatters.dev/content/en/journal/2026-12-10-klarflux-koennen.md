---
title: "Not just wanting to, but being able to"
description: "How klarflux now also checks skills when matching a job, using a short competence profile in the prompt and a rule in code."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
sourceHash: "4832be8c54dd80c4"
machineTranslated: true
---

## Context

A job that sounds good is not yet a job I can do. A good mountain guide therefore does not just ask which tour someone wants to do, but also about fitness and equipment. Up to 10 December, klarflux’s fit check mainly asked whether I wanted a role. When reviewing the shortlist, I therefore looked at why I reject jobs that were considered a fit. Most often, they lacked experience that the job absolutely requires, and jobs that were only considered a fit on the basis of their title were the ones I kept least often. So the check was too generous in two places.

## Approach

The obvious move would have been to feed the model my complete experience inventory. But that is around 70,000 characters per call, full of details that do not matter for this question. Instead, we added a short profile in my account, like the one a mountain guide would also ask for before the tour, in three groups: what I can do, what I am currently building, and what I am missing. I checked and approved it myself, and it lives only in the profile, not in the repository.

If a job ad requires something essential and central that I do not have, the job does not fit. Desirable or learnable things, on the other hand, never rule it out, and the model does not draw conclusions from words like “Senior” or “Lead” alone. The fact that a title alone is never enough for “fits” is a rule, not an assessment, so the code enforces it as well: if “fits” comes back without ad text, the code turns it into “uncertain”. The decision is set out in ADR-0033, because it replaces the previous, deliberately generous line.

## Result

The test set was deliberately expanded with jobs missing a mandatory requirement and with jobs that had only desirable requirements. In ten runs, the new prompt did not lose any suitable jobs, and the quality gate now measures against this new baseline. Open jobs were then reassessed once. The shortlist is therefore closer to what I can realistically get.

The mountain guide picture falls short in one respect: they can see their group in front of them. The model only knows me from the short profile that I checked and approved myself.

**What I take from this:** A short, curated competence profile in the prompt works better than the whole experience inventory, because context engineering sharpens the question instead of diluting it. Anything that is a fixed rule belongs in code as a guardrail, not just in the prompt, and every prompt change needs expanded test cases and a new baseline.
