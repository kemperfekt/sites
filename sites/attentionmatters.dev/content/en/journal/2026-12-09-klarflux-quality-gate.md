---
title: "Three weighings instead of one"
description: "How a quality gate for LLM evaluations with baseline and median stops turning red for no reason."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "3e91f7da74b6cb3b"
machineTranslated: true
---

## Context

klarflux had an evaluation that turned red even though nothing had changed in the code, and a signal that is red for no reason no longer tells you anything. It was like a bathroom scale that shows a different weight every time: if you weigh once and compare it with a fixed threshold, you can end up getting alarmed without cause.

The AI steps in klarflux, such as judging whether a position fits my profile, are checked with a synthetic test set: made-up adverts for which the correct result is known. Until now, this check ran once and compared against a fixed 80 percent. But language models do not respond exactly the same every time, and so the check on the unchanged main branch was red on two different days, once because two answers were missing and once because an answer had been cut off.

That was a real problem, because I do not review the code myself, but rely on signals like this. One important change, protection against manipulated adverts, was therefore blocked.

## Approach

First, we measured instead of guessing. Each of the four AI steps ran ten to fifteen times on the unchanged version. The differences always affected the same few edge cases, for example a suitable position that was classified as “uncertain”, and there was no expensive error in any run.

The new gate is built on that, and it works like weighing: measure several times and take the middle value. Each step runs three times, and the middle run, the median, is judged against the worst run on the unchanged version. A change only fails if it pushes the typical run below the previous worst result. We count missing answers separately from wrong ones and ask about them once.

Some errors, however, fail immediately no matter what the rate looks like: if a suitable position is lost, or if a reason for exclusion is detected when none exists. Errors like that would hide a good position from me, and no statistic should balance that out.

## Result

On the unchanged version, the gate is now green in every run, and the summary shows which cases vary for each step. Right after that, we were able to use it to check the postponed change, the protection against manipulated adverts.

The scale analogy falls short in one respect: a scale fluctuates randomly in both directions. A language model mainly fluctuates on certain edge cases, and that is why each step gets its own baseline.

**What I take from this:** LLM outputs are not deterministic, so a single run against a fixed threshold is not a reliable test. A robust quality gate needs a measured baseline of normal variation, the median across several runs, and hard error classes that fail regardless of the percentage. That is how a flaky test becomes a signal again, one you can rely on for merge decisions.
