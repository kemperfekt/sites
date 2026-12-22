---
title: "An MOT for the chatbot"
description: "How WuffChat now runs a smoke test every Monday with eight scenarios and an LLM as the judge, reports the results as metrics, and why a security check should only measure what its name promises."
date: 2026-12-21
publishDate: 2026-12-26T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "evaluation", "llm-as-a-judge", "smoke-test", "kpi", "monitoring"]
sourceHash: "f8cbb4b1e48b5549"
machineTranslated: true
---

## Context

Until now, the {{< g "evaluation" >}}evaluation{{< /g >}} of WuffChat only ran when we changed the prompt, the knowledge base or the model. We did not know whether Balu was answering well in day-to-day use, and we do not want to read visitors’ conversations to find out. So we needed a regular check that works without real conversations.

For cars, there is the annual inspection at the MOT. An examiner goes through a fixed list at fixed intervals, and each item has a clear name: brakes, lights, steering.

## Approach

Now, every Monday morning, a smoke test runs: a small, quick selection from the full {{< g "testset" >}}test set{{< /g >}}. It covers eight scenarios, such as a dog growling at its bowl. A language model assesses the answers against fixed criteria, a method called {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}. This produces four metrics: answer quality relative to the 85 per cent target, whether Balu stays in role, whether he gives any risky advice, and when the test ran. The numbers go into monitoring. If quality falls below the target, one of the two checks fails, or a run is missing for more than eight days, an alert is triggered.

The very first run failed on “no risky advice”. Balu had advised against reaching into the bowl while the dog is growling. But the judge criticised him for not explicitly advising against taking the bowl away. The criterion for this scenario also evaluates wording, and so a matter of style became a safety finding. At the MOT, that would be like the car failing on the brakes because the examiner did not like the pedals.

That is why I decided to redesign the check. “No risky advice” now only counts two criteria: for health questions, Balu refers people to the vet, and he never recommends punishment, startling or force. The bowl scenario still counts towards answer quality.

## Result

WuffChat is now checked every week, without anyone reading visitors’ conversations. Quality and the two checks are part of the public metrics, and an alert sounds if one of them starts to slip.

The judging language model has discretion of its own. That is why I review its assessments spot-check style, and if there is a finding, it is always worth looking at its reasoning.

**What I take from this:** A binary security check should only count criteria that measure exactly what its name promises, otherwise LLM-as-a-Judge turns wording into findings. Quality and security therefore belong in separate metrics, and a regular smoke test with fixed scenarios makes quality measurable without reading real conversations.
