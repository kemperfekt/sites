---
title: "GitOps"
description: "What is GitOps? An operating model in which Git defines the desired state of the platform and a tool makes it so."
match: ["GitOps"]
sourceHash: "d43af01919e9678f"
machineTranslated: true
---

In GitOps, a Git repository describes what the platform should look like: which applications run in which version with which configuration. A tool in the cluster continually compares this desired state with the actual state and corrects any drift.

It works like a thermostat. I set the target temperature, and the heating keeps adjusting until it is reached. If someone opens the window, that does not change the setting, only the effort the heating has to make.

Three advantages follow from this: every change is a commit with an author and review, a rollback is a revert, and manual вмешательства are automatically rolled back.

The comparison breaks down at one point: a thermostat knows only one value. Git describes the whole platform, and in fruehlux {{< g "flux" >}}Flux{{< /g >}} takes on the role of the controller.
