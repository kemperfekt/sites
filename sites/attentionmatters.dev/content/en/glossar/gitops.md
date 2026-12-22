---
title: "GitOps"
description: "What is GitOps? An operating model in which Git defines the desired state of the platform and a tool makes it happen."
match: ["GitOps"]
sourceHash: "2c0a8dd9a331be83"
machineTranslated: true
---

In GitOps, a Git repository describes what the platform should look like: which applications run in which version with which configuration. A tool in the cluster continuously compares this desired state with the actual state and corrects any differences.

It works like a thermostat. I set the target temperature, and the heating keeps adjusting until it is reached. If someone opens the window, that does not change the setting, only the effort required from the heating.

Changes become traceable through Git and can be reviewed beforehand. I can restore an earlier desired state with a commit. Deviations are corrected for the resources that the GitOps tool manages.
