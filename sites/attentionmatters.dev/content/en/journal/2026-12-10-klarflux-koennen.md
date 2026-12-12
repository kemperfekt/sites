---
title: "Not just wanting to, but being able to"
date: 2026-12-10
draft: false
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
sourceHash: "fa284af18f05e66b"
machineTranslated: true
---

The most important check in klarflux, how well a job fits my profile, has until 10 December mainly asked one question: do I want this role? Since then it also asks whether I can do it, and it no longer gives a “match” just because the title sounds good.

## Context

When reviewing the shortlist, I looked at why I reject jobs that klarflux had marked as a fit. The most common reasons were missing experience or skills that the job clearly requires, then location, travel, and a missing subject area. And I kept the fewest jobs that were only considered a fit based on their title, because there was no job description. So the check was too generous in two places: it only knew my role profile and not my skills, and it inferred more from a title than is actually there.

## Approach

The obvious idea would have been to give the model my complete set of experience. But that would be around 70,000 characters per call, full of details that do not matter for this question. Instead, we added a short section to my profile in three groups: what I can do, what I am currently building, and what I lack. I checked and approved it myself, and it lives only in the profile, not in the repository. If a listing requires something essential and central that I lack, the job is not a fit. Desirable or learnable things, by contrast, never rule it out, and the model does not draw conclusions from words like “Senior” or “Lead” alone.

That a title on its own is never enough for “match” is a rule, not an assessment, so the code enforces it as well: if “match” still comes back without a job description, the code turns it into “uncertain”. We recorded the decision in ADR-0033 because it replaces the previous, deliberately generous line. And because a changed profile would otherwise only apply to new jobs, open jobs are reassessed once after that.

## Result

The test set was expanded for this purpose, including jobs that lack a mandatory requirement and jobs with only desirable requirements. Over ten runs, the new prompt did not lose a single matching job, and the quality gate now measures against this new baseline. For me, that means a shortlist that is closer to what I can realistically get, and fewer jobs that I have to filter out only once I start reading them.
