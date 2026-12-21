---
title: "Quality Gate"
description: "What is a Quality Gate? An automatic check that only lets a change through if it meets defined thresholds."
match: ["Quality Gate", "Quality Gates"]
sourceHash: "46e65332efe3857c"
machineTranslated: true
---

A Quality Gate is a check in the pipeline that a change has to pass before it can go into the main branch. It checks measurable thresholds: tests green, no known security issue, {{< g "evaluation" >}}Evaluation{{< /g >}} above the target value.

At the airport, that is the security check. Nobody negotiates there about whether the bottle of water can go through this time. The rule is set in advance, and it applies equally to everyone.

The value of a Quality Gate is that it never gets tired and makes no exceptions because of time pressure. When agents write code, it becomes the most important check, because nobody reads every line.

A Quality Gate only finds what it is looking for. For me, a target without a check is therefore explicitly considered open.
