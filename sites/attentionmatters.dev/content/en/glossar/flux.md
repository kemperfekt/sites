---
title: "Flux"
description: "What is Flux? A GitOps tool that continuously compares Kubernetes clusters with the state in a Git repository."
match: ["Flux"]
sourceHash: "74c491904ef5f996"
machineTranslated: true
---

Flux is the regulator in a {{< g "gitops" >}}GitOps{{< /g >}} setup. It runs in the {{< g "kubernetes" >}}Kubernetes{{< /g >}} cluster, reads the Git repository at short intervals, and applies changes until the cluster matches the described state exactly.

You can think of Flux as a caretaker with a blueprint. It walks through the house regularly, compares every room with the plan, and puts back anything someone has moved. New requests only reach it through the plan.

If needed, Flux also decrypts secrets that are stored in the repository encrypted with {{< g "sops" >}}SOPS{{< /g >}}, and it reports for each component whether it is ready. A pipeline uses exactly this message to only count a rebuild as successful once all applications are running again.

There is one place where the analogy falls short: a caretaker notices a fault immediately. Flux stops delivery if it encounters a secret it cannot read, and without an alert that only becomes apparent later.
