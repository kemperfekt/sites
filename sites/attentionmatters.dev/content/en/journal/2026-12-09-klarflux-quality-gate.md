---
title: "Three weighs instead of one"
description: "How a quality gate for LLM evaluations with a baseline and median stops turning red for no reason."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "f354196bcbb80899"
machineTranslated: true
---

## Context

klarflux had an {{< g "evaluation" >}}evaluation{{< /g >}} that went red even though nothing had changed in the code, and a signal that goes red for no reason says nothing any more. It was like a bathroom scale that shows something different every time you stand on it: if you weigh once and compare it with a fixed limit, you may get a scare for no reason.

The AI steps in klarflux, such as judging whether a role fits my profile, are checked with a synthetic test set: invented job ads for which the correct result is known. So far, this check ran once and compared against a fixed 80 per cent. But language models do not answer the same way every time, and so on two days the check on the unchanged main branch was red, once because two answers were missing and once because an answer was cut off.

That was a real problem, because I do not review the code myself, but rely on signals like this. A major change, the protection against manipulated job ads, was therefore on hold.

## Approach

First, we measured instead of guessing. Each of the four AI steps ran ten to fifteen times on the unchanged branch. The deviations always involved the same few edge cases, for example a matching role being classified as “uncertain”, and an expensive error was not present in any run.

The new gate builds on that, much like weighing: measure several times and take the middle value. Each step runs three times, and the middle run, the median, is judged against the worst run on the unchanged branch. So a change only fails if it pushes the typical run below the previous worst result. We count missing answers separately from wrong ones and ask about them once more.

Some errors, however, fail immediately, no matter what the percentage looks like: if a matching role is lost, or if a reason for exclusion is detected that does not exist. Such errors would hide a good role from me, and no statistic is allowed to make up for that.

## Result

On the unchanged branch, the gate is now green in every run, and the summary shows which cases vary for each step. Right after that, we were able to use it to check the postponed change, the protection against manipulated job ads.

**What I take away from this:** LLM outputs are not deterministic, so a single run against a fixed threshold is not a reliable test. A robust {{< g "quality-gate" >}}quality gate{{< /g >}} needs a measured baseline of normal variation, the median over several runs, and hard error classes that fail regardless of any percentage. That turns a flaky test back into a signal you can rely on for merge decisions.
