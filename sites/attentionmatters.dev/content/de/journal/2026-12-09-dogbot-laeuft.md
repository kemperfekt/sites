---
title: "WuffChat läuft auf meinem Cluster"
description: "Wie WuffChat per GitOps mit Flux und SOPS auf die eigene Kubernetes-Plattform fruehlux kam, und wo die Kette noch hakte."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
---

## Kontext

Am 9. Dezember sollte WuffChat zum ersten Mal auf fruehlux laufen, meiner eigenen {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Plattform. Die Aufteilung stand fest: Das dogbot-Repository baut und testet die Anwendung, fruehlux liefert sie aus. Am Morgen gab es dafür aber auf beiden Seiten noch keinen Weg, und WuffChat selbst hatte noch keinen Agent-Kern und keine Chat-Schnittstelle.

## Vorgehen

Auf der dogbot-Seite haben wir an diesem Tag den Agent-Kern gebaut, dazu die Chat-Schnittstelle mit Grenzen für Länge und Anzahl der Anfragen und ein Container-Image. Das Image wird bei jedem Pull Request gebaut und mit einem kurzen Smoke-Test geprüft, so wie fruehlux es später startet, und jeder Merge auf `main` veröffentlicht ein neues.

Auf der fruehlux-Seite läuft {{< g "flux" >}}Flux{{< /g >}}, ein {{< g "gitops" >}}GitOps{{< /g >}}-Werkzeug, das jede Minute ins Repository schaut und den Cluster auf den dort beschriebenen Stand bringt. Flux arbeitet wie ein Hausmeister mit Bauplan: Er geht regelmäßig durchs Haus und stellt alles so hin, wie es im Plan steht, und wer etwas ändern will, ändert den Plan. Neue Images holt ein geplanter Job, der dafür selbst einen Pull Request öffnet. Bei grüner CI wird er automatisch gemergt, und ein Revert ist der Rollback. dogbot hat dabei keine Schreibrechte auf fruehlux. Den OpenAI-Schlüssel verschlüsselt {{< g "sops" >}}SOPS{{< /g >}}, sodass er im öffentlichen Repository liegen kann und nur der Cluster ihn lesen kann.

## Ergebnis

Um 23:35 Uhr habe ich den Pull Request gemergt, der in einer Datei die Zahl der Instanzen von 0 auf 1 setzt, und kurz danach lief WuffChat: meine erste eigene Anwendung auf der eigenen Plattform. Jede Version auf dem Cluster hat seitdem einen Eintrag in der Git-Historie, und Starten oder Stoppen ist eine Änderung in einer Zeile. Von außen erreichbar war WuffChat an diesem Abend noch nicht, das kam erst mit der öffentlichen Adresse.

Ganz rund lief die Kette zugegebenermaßen nicht: Der geplante Job für neue Images ist in den Tagen danach nicht zuverlässig von selbst gelaufen und musste von Hand angestoßen werden.

![kubectl zeigt den DogBot-Pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

An einer Stelle hinkt das Bild vom Hausmeister: Ein Mensch würde nachfragen, wenn der Plan seltsam aussieht. Flux setzt um, was auf `main` steht, und deshalb schützt die CI genau diesen Zweig.

**Was ich daraus mitnehme:** Mit GitOps (Flux) wird jedes Deployment zu einem Commit, und ein Rollback ist ein Revert. Die Trennung von Build (Anwendungs-Repository) und Auslieferung (Plattform-Repository) per Pull Request hält die Schreibrechte klein. Secrets lassen sich mit SOPS verschlüsselt im Repository ablegen, solange nur der Cluster den Schlüssel besitzt.
