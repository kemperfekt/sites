---
title: "Flux"
description: "Was ist Flux? Ein GitOps-Werkzeug, das Kubernetes-Cluster laufend mit dem Stand in einem Git-Repository abgleicht."
match: ["Flux"]
---

Flux ist der Regler in einem {{< g "gitops" >}}GitOps{{< /g >}}-Setup. Es läuft im {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Cluster, liest in kurzen Abständen das Git-Repository und wendet Änderungen an, bis der Cluster genau dem beschriebenen Zustand entspricht.

Man kann sich Flux wie einen Hausmeister mit Bauplan vorstellen. Er geht regelmäßig durchs Haus, vergleicht jeden Raum mit dem Plan und stellt zurück, was jemand verschoben hat. Neue Wünsche kommen nur über den Plan zu ihm.

Flux entschlüsselt auf Wunsch auch Secrets, die mit {{< g "sops" >}}SOPS{{< /g >}} verschlüsselt im Repository liegen, und meldet für jeden Baustein, ob er bereit ist. Genau diese Meldung nutzt eine Pipeline, um einen Neuaufbau erst als erfolgreich zu werten, wenn alle Anwendungen wieder laufen.

An einer Stelle hinkt das Bild: Ein Hausmeister merkt einen Fehler sofort. Flux bricht bei einem unlesbaren Secret die Auslieferung ab, und ohne Alarm fällt das erst später auf.
