---
title: "Evaluation"
description: "What is an evaluation for language models? A repeatable measurement of whether an AI system solves the task as it should."
match: ["Evaluation"]
sourceHash: "05f518db39a5863a"
machineTranslated: true
---

A language model does not always give the same answer to the same question, so a single test is not enough. An evaluation measures the quality of an AI system in a repeatable way: defined tasks, fixed criteria, and an assessment that can be compared across runs.

It is like a wine tasting with a scoring sheet. If you only sip once, you get an impression. If you taste several glasses with a fixed sheet, you can say whether the new vintage is better.

A distinction is made between offline evaluation on a {{< g "testset" >}}test set{{< /g >}}, which checks a change as a {{< g "quality-gate" >}}Quality Gate{{< /g >}} before it is merged, and field evaluation on real data, which shows whether the quality is confirmed in the real cases examined.

Assessment is often done by a second language model, whose judgements I check in samples.
