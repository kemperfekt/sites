---
title: "Weight it three times instead of once"
description: "How a quality gate for LLM evaluations with a baseline and median stops turning red for no reason."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
sourceHash: "5e93aa2a334ea0db"
machineTranslated: true
---

## Context

klarflux had an {{< g "evaluation" >}}evaluation{{< /g >}} that turned red even though nothing had changed in the code, and a signal that turns red for no reason is no longer saying anything useful. It was like a bathroom scale showing a different number every time: if I weigh something once and compare it with a fixed threshold, I sometimes get a scare for no reason.

The AI steps in klarflux, for example deciding whether a role fits my profile, are checked with a synthetic test set: invented adverts for which the correct result is already known. Until now, this check ran once and compared the result against a fixed 80 per cent. But language models do not answer the same way every time, so on two days the check on the unchanged main branch was red, once because of two missing answers and once because of a truncated answer.

That was a real problem, because merge decisions depend on signals like this. One important change, the protection against manipulated adverts, was therefore blocked.

## Approach

First we measured instead of guessing. Each of the four AI steps ran ten to fifteen times on the unchanged version. The differences always concerned the same few border cases, for example a matching role that was classified as “uncertain”, and no run contained an expensive error.

The new gate is built on that, and it works like weighing something: measure several times and take the middle value. Each step runs three times, and the middle run, the median, is judged against the worst run on the unchanged version. A change only gets through if it pushes the typical run below the previous worst result. We count missing answers separately from wrong ones and retry them once.

Some errors, by contrast, fail immediately, no matter what the percentage looks like: if a matching role is lost or an exclusion reason is detected when none exists. Those errors would hide a good role from me, and no statistic should make up for that.

## Result

In two control runs on the unchanged version, the gate was green, and the summary shows which cases vary for each step. Straight after that we could use it to check the postponed change, the protection against manipulated adverts.

**What I take away from this:** LLM outputs are not deterministic, so a single run against a fixed threshold is not a reliable test. A robust {{< g "quality-gate" >}}quality gate{{< /g >}} needs a measured baseline of normal variation, the median over several runs, and hard error classes that fail regardless of the percentage. That turns a flaky test back into a signal I can use for merge decisions.
