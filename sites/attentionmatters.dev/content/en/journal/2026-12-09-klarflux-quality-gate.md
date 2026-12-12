---
title: "Red, even though nothing had changed"
description: "How a quality gate for LLM evaluations with baseline and median stops turning red for no reason."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "4093998b132cfb9f"
machineTranslated: true
---

klarflux had an evaluation that turned red even though nothing in the code had changed. But a signal that is red for no reason no longer tells you anything. Since 9 December, the evaluation has therefore been measured against a baseline, against what the unchanged state actually achieves. That makes it a quality gate I can trust.

## Context

The AI steps in klarflux, such as judging whether a role fits my profile, are checked with a synthetic test set: invented job ads for which the correct result is known. Until now, this check ran once and compared against a fixed 80 per cent. But language models do not answer the same way every time, and so the check on the unchanged main branch was red on two days, once because of two missing answers and once because of a truncated answer.

That was a real problem, because I do not review the code myself but rely on signals like these. An important change, protection against manipulated ads, was therefore blocked.

## Approach

First we measured instead of guessing. Each of the four AI steps ran ten to fifteen times on the unchanged state. The differences always affected the same few edge cases, for example a suitable role that was classified as “uncertain”, and a costly error never appeared in any run.

The new gate builds on that. Each step runs three times, and the middle run, the median, is judged against the worst run on the unchanged state. A change only passes if it pushes the typical run below the previous worst result. We count missing answers separately from wrong ones and ask about them once again.

Some errors, on the other hand, fail immediately, whatever the pass rate looks like: if a suitable role is lost or a reason for exclusion is detected that does not exist. Such errors would hide a good role from me, and no statistic is allowed to make up for that.

## Result

On the unchanged state, the gate is now green on every run, and the summary shows which cases vary for each step. Right after that, we were able to use it to check the deferred change, protection against manipulated ads.

**What I take away from this:** LLM outputs are not deterministic, so a single run against a fixed threshold is not a reliable test. A robust quality gate needs a measured baseline of normal variation, the median across several runs, and hard error classes that fail regardless of any pass rate. That turns a flaky test back into a signal you can base merge decisions on.
