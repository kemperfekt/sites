---
title: "Flux"
description: "What is Flux? A GitOps tool that continuously compares Kubernetes clusters with the state in a Git repository."
match: ["Flux"]
sourceHash: "5e8b4839a2c133df"
machineTranslated: true
---

Flux is the control knob in a {{< g "gitops" >}}GitOps{{< /g >}} setup. It runs in the {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster, reads the Git repository at short intervals, and applies changes until the cluster exactly matches the described state.

You can think of Flux as a caretaker with a blueprint. It regularly walks through the house, compares each room with the plan, and puts back what someone has moved. New requests only reach it through the plan.

If needed, Flux also decrypts secrets that are stored encrypted in the repository with {{< g "sops" >}}SOPS{{< /g >}}, and reports for each building block whether it is ready. A pipeline uses exactly this report to count a rebuild as successful only when all applications are running again.

If Flux stops delivery because it cannot read a secret, this may only become apparent later, without an alert.
