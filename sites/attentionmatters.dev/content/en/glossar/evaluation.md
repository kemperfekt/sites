---
title: "Evaluation"
description: "What is an evaluation for language models? A repeatable measurement of whether an AI system solves the task as it should."
match: ["Evaluation"]
sourceHash: "af2703771f33c4e3"
machineTranslated: true
---

A language model never answers exactly the same way twice, so a single test is not enough. An evaluation measures the quality of an AI system in a repeatable way: fixed tasks, fixed criteria, and an assessment that can be compared across runs.

It is like a wine tasting with a scoring sheet. If you only take one sip, you get an impression. If you taste several glasses with a fixed sheet, you can say whether the new vintage is better.

There is the offline evaluation on a {{< g "testset" >}}test set{{< /g >}}, which runs before each change as a {{< g "quality-gate" >}}quality gate{{< /g >}}, and the field evaluation on real data, which shows whether the system delivers in operation what the test promises.

The image breaks down in one place: a wine expert judges for themselves. With us, a second language model often does the judging, and I check its verdicts in samples.
