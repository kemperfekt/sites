---
title: "Not just wanting, but being able to"
description: "How klarflux now also checks skills when matching a role, using a short competence profile in the prompt and a rule in the code."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
sourceHash: "2e02ad662460fb98"
machineTranslated: true
---

## Context

A role that sounds good is not yet a role I can fill. Up to 10 December, the matching check in klarflux mainly asked whether I want a role. When reviewing the shortlist, I therefore looked at why I rejected roles that had been marked as a match. Most often, there was a lack of experience that the role absolutely requires, and I kept roles based only on their title as a match least often. So the check was too generous in two places.

## Approach

The obvious thing would have been to give the model my complete experience inventory. But that is around 70,000 characters per call, full of details that do not matter for this question. Instead, we created a short section in my profile, in three groups: what I can do, what I am currently building, and what I am missing. I checked and approved it myself, and it lives only in the profile, not in the repository.

If an advert requires something essential and central that I do not have, the role is not a match. Desirable or learnable things, by contrast, never rule it out, and the model draws no conclusions from words like “Senior” or “Lead” alone. A title alone is never enough for “match”; that is a rule, not an assessment, so the code enforces it as well: if “match” comes back without advert text, the code turns it into “unsure”. The decision is set out in ADR-0033, because it replaces the previous, deliberately generous approach.

## Result

The test set was deliberately expanded with roles that were missing a mandatory requirement and roles with only desirable requirements. In ten runs, the new prompt did not lose a single suitable role, and the quality gate now measures against this new baseline. Open roles were then reassessed once more. The shortlist is now closer to what I can realistically get.

**What I take from this:** A short, curated competence profile in the prompt works better than the whole experience inventory, because context engineering sharpens the question rather than blurring it. Anything that is a fixed rule belongs as a guardrail in the code, not just in the prompt, and every prompt change needs expanded test cases and a new baseline.
