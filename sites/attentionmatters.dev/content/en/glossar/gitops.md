---
title: "GitOps"
description: "What is GitOps? An operating model in which Git defines the desired state of the platform and a tool makes it happen."
match: ["GitOps"]
sourceHash: "1ca07c9834d1e307"
machineTranslated: true
---

In GitOps, a Git repository describes what the platform should look like: which applications run in which version with which configuration. A tool in the cluster continuously compares this desired state with the actual state and corrects any differences.

It works like a thermostat. I set the target temperature, and the heating keeps adjusting until it is reached. If someone opens the window, that does not change the setting, only the effort required from the heating.

This leads to three advantages: every change is a commit with an author and review, a rollback is a revert, and manual interventions are automatically undone.
