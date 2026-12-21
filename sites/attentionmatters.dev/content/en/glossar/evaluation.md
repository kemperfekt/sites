---
title: "Evaluation"
description: "What is an evaluation for language models? A repeatable measurement of whether an AI system solves the task as it should."
match: ["Evaluation"]
sourceHash: "c3f3110988061b5f"
machineTranslated: true
---

A language model never responds the same way twice, so a single test is not enough. An evaluation measures the quality of an AI system in a repeatable way: defined tasks, fixed criteria, and an assessment that can be compared across runs.

It is like a wine tasting with a scoring sheet. If you only sip once, you get an impression. If you taste several glasses with a fixed sheet, you can say whether the new vintage is better.

A distinction is made between offline evaluation on a {{< g "testset" >}}test set{{< /g >}}, which runs before every change as a {{< g "quality-gate" >}}Quality Gate{{< /g >}}, and field evaluation on real data, which shows whether the system in use delivers what the test promises.

Assessment is often done by a second language model, whose judgements I check in samples.
