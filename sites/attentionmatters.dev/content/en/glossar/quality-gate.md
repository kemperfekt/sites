---
title: "Quality Gate"
description: "What is a quality gate? An automatic check that only lets a change through if it meets defined thresholds."
match: ["Quality Gate", "Quality Gates"]
sourceHash: "c4f415066d087716"
machineTranslated: true
---

A quality gate is a check in the pipeline that a change has to pass before it is allowed into the main branch. It checks measurable thresholds: tests green, no known security issue, {{< g "evaluation" >}}evaluation{{< /g >}} above the target value.

At the airport, this is the security check. Nobody negotiates there about whether the bottle of water can come through this time. The rule is set in advance, and it applies to everyone in the same way.

The value of a quality gate is that it does not get tired and does not make exceptions because of time pressure. When agents write code, it becomes the most important check, because nobody reads every line.

The picture falls short in one respect: a security check only finds what it is looking for, and it is the same with a quality gate. For me, a target that has no check is therefore explicitly considered open.
