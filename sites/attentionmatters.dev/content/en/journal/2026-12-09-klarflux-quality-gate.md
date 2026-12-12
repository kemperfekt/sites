---
title: "A quality gate I can trust"
date: 2026-12-09
draft: false
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "c2e890ba6ae0c865"
machineTranslated: true
---

klarflux had an evaluation that went red, even though nothing had changed. But a
signal that is red for no reason no longer tells me anything. Since 9 December, the
evaluation has therefore been measured against a baseline, against what the unchanged
state actually achieves, and is now a quality gate I can trust.

## Context

The AI steps in klarflux, for example judging whether a role fits my profile, are
checked with a synthetic test set: invented adverts for which the correct result is
known. If a prompt changes, it has to pass this test set. Up to now, the check ran once
and compared against a fixed 80 per cent. But language models do not answer the same
way every time, and so the check was red on the unchanged main branch on two days: once
because two answers were missing, and once because one model answer was cut off and
therefore unusable. Because I do not review the code myself, but rely on signals like
this, that was a real problem: an important change, the protection against manipulated
adverts, was blocked until the check said something meaningful again.

## Approach

First, we measured instead of guessing. Each of the four AI steps ran ten to fifteen
times on the unchanged version. This showed that the deviations always affect the same
few edge cases, for example a matching role that is classified as “uncertain”. There
was no expensive failure in any run.

The new gate is built on that. Each step runs three times, and the middle run, the
median, is measured against the worst run we measured on the unchanged version. A change
only fails if it pushes the typical run below the previous worst result. Missing answers
are counted separately from wrong ones and are queried once more, just as the daily run
would do the next day. And there are errors that fail immediately regardless of any
score: if a matching role is lost or an exclusion reason is detected that does not
exist. These errors would hide a good role from me, and no statistics should be allowed
to compensate for that.

## Result

A programme now replaces four separate evaluation scripts, all steps continue even if an
earlier one fails, and the summary shows which cases vary for each step. On the
unchanged version, the gate is green in every run. Straight after that, we were able to
use it to check the postponed change, the protection against manipulated adverts, which
I will write about in the next post. For me, this is an important lesson in working with
language models: a single run against a fixed threshold is not a test unless you know
the normal spread.
