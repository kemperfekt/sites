---
title: "Not just wanting, but being able"
description: "How klarflux now also checks skills when assessing a role fit, using a short competence profile in the prompt and a rule in the code."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
sourceHash: "38020ae612bf32f2"
machineTranslated: true
---

## Context

A role that sounds good is not yet a role I can do. A good mountain guide therefore asks not only which tour someone wants to take, but also about fitness and equipment. Until 10 December, the fit check in klarflux mainly asked whether I want a role. When reviewing the shortlist, I therefore looked at why I reject roles that were judged to fit. Most often, they lacked experience that the role absolutely requires, and roles that were judged to fit only on the basis of their title were the ones I kept least often. The check was therefore too generous in two places.

## Approach

The obvious move would have been to give the model my complete inventory of experience. But that would mean around 70,000 characters per call, full of details that are irrelevant to this question. Instead, we created a short profile in my account, just as a mountain guide would ask before a tour, in three groups: what I can do, what I am currently building up, and what I am missing. I checked and approved it myself, and it lives only in the profile, not in the repository.

If an advert requires something that I lack, both absolutely and centrally, then the role does not fit. Desirable or learnable things, by contrast, never rule it out, and the model draws no conclusions from words like “Senior” or “Lead” alone. The fact that a title on its own is never enough for “fits” is a rule, not an assessment, so the code enforces it as well: if “fits” comes back without any advert text, the code turns it into “uncertain”. The decision is recorded in ADR-0033, because it replaces the previous, deliberately generous line.

## Outcome

The test set was deliberately expanded with roles missing a mandatory requirement and with roles that only had desirable requirements. In ten runs, the new prompt did not lose a single suitable role, and the {{< g "quality-gate" >}}Quality Gate{{< /g >}} now measures against this new baseline. Open roles were then reassessed once. The shortlist is now closer to what I can realistically get.

**What I take from this:** A short, curated competence profile in the prompt works better than the whole inventory of experience, because Context Engineering sharpens the question instead of diluting it. Anything that is a fixed rule belongs as a guardrail in the code, not only in the prompt, and every prompt change needs extended test cases and a new baseline.
