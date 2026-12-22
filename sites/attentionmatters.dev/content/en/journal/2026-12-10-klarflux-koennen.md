---
title: "Not just wanting, but being able"
description: "How klarflux now also checks skills when matching a role, using a short competence profile in the prompt and a rule in the code."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
sourceHash: "8818a6e0adcc8902"
machineTranslated: true
---

## Context

A role that sounds good is not yet a role I can fill. A good mountain guide therefore does not only ask which tour someone wants to do, but also about fitness and equipment. Up to 10 December, the matching check in klarflux mainly asked whether I wanted a role. So when reviewing the shortlist, I looked at why I rejected jobs that had been marked as a fit. Most often it came down to experience and skills the check had not asked about at all, and the jobs I kept least often were those that had been marked as a fit purely on the basis of their title. So the check was too generous in two places.

## Approach

The obvious step would have been to give the model my complete inventory of experience. But that amounts to around 70,000 characters per call, full of details that do not matter for this question. Instead, we created a short summary in my profile, just as a mountain guide would ask for before the tour, in three groups: what I can do, what I am currently building, and what I am missing. I checked and approved it myself, and it lives only in the profile, not in the repository.

If a job ad requires something that is essential and central, and I am missing it, the role does not fit. Desirable or learnable things, on the other hand, never rule it out, and the model draws no conclusions from words like “Senior” or “Lead” alone. That a title alone is never enough for “fit” is a rule, not an assessment, so the code enforces it as well: if “fit” comes back without ad text, the code turns it into “uncertain”. The decision is set out in ADR-0033, because it replaces the previous, deliberately generous line.

## Result

The test set was deliberately expanded to include roles with missing mandatory requirements and roles with only desirable requirements. In ten runs, the new prompt did not lose a single matching role, and the {{< g "quality-gate" >}}Quality Gate{{< /g >}} now measures against this new baseline. klarflux will reassess open roles in the next runs. The matching check now answers two questions instead of one: whether I want a role, and whether I can fill it.

**What I take away from this:** A short, curated competence profile in the prompt is good context engineering: it contains only what matters for the question and can be checked completely. Anything that is a fixed rule belongs as a guardrail in the code, not just in the prompt, and every prompt change needs extended test cases and a new baseline.
