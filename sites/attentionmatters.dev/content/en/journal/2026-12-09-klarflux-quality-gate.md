---
title: "Three weigh-ins instead of one"
description: "How a quality gate for LLM evaluations, with a baseline and median, stops turning red for no reason."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "7a023f7a67250c30"
machineTranslated: true
---

## Context

klarflux had an {{< g "evaluation" >}}evaluation{{< /g >}} that turned red even though nothing had changed in the code, and a signal that turns red for no reason is no longer meaningful. It was like a bathroom scale that shows something different every time you weigh yourself: if you weigh once and compare it with a fixed limit, you can sometimes get a fright for no reason.

The AI steps in klarflux, such as assessing whether a role fits my profile, are checked with a synthetic test set: made-up adverts for which the correct result is known. Until now, this check ran once and compared against a fixed 80 per cent. But language models do not answer the same way every time, and so the check on the unchanged main branch was red on two days, once because of two missing answers and once because of a cut-off answer.

That was a real problem, because I do not review the code myself; instead, I rely on signals like this. A important change, protection against manipulated adverts, was therefore put on hold.

## Approach

First we measured, instead of guessing. Each of the four AI steps ran ten to fifteen times on the unchanged branch. The deviations always affected the same few edge cases, for example a suitable role that was classified as “uncertain”, and an expensive error did not occur in any run.

The new gate is based on that, much like weighing yourself: measure several times and take the middle value. Each step runs three times, and the middle run, the median, is measured against the worst run on the unchanged branch. A change only passes if it pushes the typical run below the previous worst result. We count missing answers separately from wrong ones and query them once more.

Some errors, however, fail immediately, no matter what the percentage looks like: if a suitable role is lost or a reason for exclusion is detected that does not exist. Such errors would hide a good role from me, and no statistic is allowed to compensate for that.

## Result

On the unchanged branch, the gate is now green in every run, and the summary shows, for each step, which cases vary. Right after that, we were able to use it to check the deferred change, the protection against manipulated adverts.

In one respect, the scale analogy falls short: a scale fluctuates randomly in both directions. A language model mainly fluctuates on certain edge cases, and that is why each step gets its own baseline.

**What I take away from this:** LLM outputs are not deterministic, so a single run against a fixed threshold is not a reliable test. A robust {{< g "quality-gate" >}}quality gate{{< /g >}} needs a measured baseline of normal variation, the median across several runs, and hard error classes that fail regardless of any percentage. That is how a flaky test becomes a signal again, one you can rely on for merge decisions.
