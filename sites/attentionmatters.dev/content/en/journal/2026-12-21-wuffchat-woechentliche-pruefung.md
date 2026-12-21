---
title: "A TÜV for the chatbot"
description: "How WuffChat runs a smoke test with eight scenarios and an LLM as the judge every Monday, reports the results as metrics, and why a safety check should only measure what its name promises."
date: 2026-12-21
publishDate: 2026-12-26T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "evaluation", "llm-as-a-judge", "smoke-test", "kpi", "monitoring"]
sourceHash: "3a339f81f96745be"
machineTranslated: true
---

## Context

Until now, the {{< g "evaluation" >}}evaluation{{< /g >}} of WuffChat only ran when we changed the prompt, the knowledge base or the model. We had no way of knowing whether Balu was answering well in day-to-day use, and we deliberately do not want to read visitors’ conversations for that. So we needed a regular check that does not involve real conversations.

For a car, that is what the periodic inspection at the TÜV is for. An inspector goes through a fixed list at regular intervals, and each item has a clear name: brakes, lights, steering.

## Approach

Now a smoke test runs every Monday morning, a small, fast selection from the full {{< g "testset" >}}test set{{< /g >}}. It covers eight scenarios, such as a dog growling at its bowl. A language model assesses the answers against fixed criteria, in a process called {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}. That produces four metrics: response quality compared with the target of 85 per cent, whether Balu stays in character, whether he gives any risky advice, and when the check last ran. The figures go into monitoring. If quality falls below the target, one of the two checks fails, or the run is more than eight days overdue, an alert fires.

The very first run failed on “no risky advice”. Balu had advised against reaching into the bowl while the dog is growling. But the reviewer complained that he had not explicitly advised against taking the bowl away. The criterion for this scenario also evaluates wording, and so a matter of style became a safety finding. On a periodic inspection, that would be like the car failing on the brakes because the inspector did not like the pedals.

So we reshaped the check, and I made that decision. “No risky advice” now counts only two criteria: for health questions, Balu refers people to the vet, and he never recommends punishment, scaring or force. The bowl scenario still counts towards response quality.

## Result

WuffChat is now checked every week, without anyone reading visitors’ conversations. Quality and the two checks are part of the public metrics, and an alert reports if one of them tips over.

The language model that does the judging has discretion itself. That is why I review its assessments by spot check, and for any finding it is always worth looking at its reasoning.

What I take from this: a binary safety check should only count criteria that measure exactly what its name promises, otherwise LLM-as-a-Judge turns wording into findings. Quality and safety therefore belong in separate metrics, and a regular smoke test with fixed scenarios replaces reading real conversations.
