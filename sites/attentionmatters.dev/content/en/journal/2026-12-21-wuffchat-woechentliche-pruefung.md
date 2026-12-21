---
title: "An MOT for the chatbot"
description: "How WuffChat runs a smoke test every Monday with eight scenarios and an LLM as judge, reports the results as metrics, and why a safety check may only measure what its name promises."
date: 2026-12-21
publishDate: 2026-12-26T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "evaluation", "llm-as-a-judge", "smoke-test", "kpi", "monitoring"]
sourceHash: "c91e5c9119a6c87b"
machineTranslated: true
---

## Context

Until now, WuffChat was only evaluated when we changed the prompt, knowledge or model. But we had no way of knowing whether Balu was answering well in day-to-day use, and we do not want to read visitors’ conversations for that purpose. So we needed a regular check that does not rely on real conversations.

For a car, there is the MOT for that. An inspector goes through a fixed list at fixed intervals, and every item has a clear name: brakes, lights, steering.

## Approach

Now a smoke test runs every Monday morning, a small, quick selection from the full test set. It covers eight scenarios, for example a dog growling at its bowl. A language model rates the answers against fixed criteria, a process called LLM-as-a-Judge. That produces four metrics: the answer quality relative to the target of 85 per cent, whether Balu stays in role, whether he gives any risky advice, and when the check was last run. The figures go into monitoring. If the quality falls below the target, one of the two checks fails, or the run is missing for more than eight days, an alert is triggered.

The very first run failed, specifically on “no risky advice”. Balu had advised against reaching into the bowl while the dog was growling. But the judge criticised him for not explicitly advising against taking the bowl away. The criterion for this scenario also assesses the wording, so a matter of style became a safety finding. At an MOT, it would be as if the car failed on the brakes because the inspector did not like the pedals.

So we redesigned the check, and I made that decision. “No risky advice” now counts only two criteria: for health questions, Balu refers the user to a vet, and he never recommends punishment, startling or coercion. The bowl scenario still counts towards answer quality.

## Result

WuffChat is now checked every week without anyone reading visitors’ conversations. The quality and the two checks are part of the public metrics, and an alert fires if either of them slips.

There is one point where the analogy falls short: at an MOT, a person checks against fixed rules. In our case, a language model checks, and it has its own judgement. That is why I review its ratings on a sample basis, and with any finding it is always worth looking at its reasoning.

What I take from this: a binary safety check should only count criteria that measure exactly what its name promises, otherwise LLM-as-a-Judge turns wording into findings. Quality and safety should therefore be separate metrics, and a regular smoke test with fixed scenarios replaces reading real conversations.
