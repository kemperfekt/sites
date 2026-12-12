---
title: "WuffChat läuft auf meinem Cluster"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
---

## Kontext

Seit dem Kurswechsel vom 8. Dezember soll WuffChat auf fruehlux laufen, meiner
eigenen Kubernetes-Plattform. Die Aufteilung stand fest: Das dogbot-Repository baut
und testet die Anwendung, fruehlux liefert sie aus. Am Morgen des 9. Dezember gab es
dafür auf beiden Seiten aber noch keinen Weg, und WuffChat selbst hatte noch keinen
Agent-Kern und keine Chat-Schnittstelle.

## Vorgehen

Auf der dogbot-Seite kamen an diesem Tag der Agent-Kern, die Chat-Schnittstelle mit
Grenzen für Länge und Anzahl der Anfragen und ein Container-Image, das bei jedem Pull
Request gebaut und mit einem kurzen Smoke-Test geprüft wird, so wie fruehlux es später
startet. Jeder Merge auf `main` veröffentlicht ein neues Image.

Auf der fruehlux-Seite läuft Flux, ein GitOps-Werkzeug, das jede Minute ins Repository
schaut und den Cluster auf den Stand bringt, der dort beschrieben ist. Neue Images
holt ein geplanter Job, der dafür selbst einen Pull Request öffnet. Der wird bei
grüner CI automatisch gemergt, und ein Revert ist der Rollback. dogbot hat dabei keine
Schreibrechte auf fruehlux. Den OpenAI-Schlüssel verschlüsselt SOPS, sodass er im
öffentlichen Repository liegen kann und nur der Cluster ihn lesen kann. Der Cluster
hat einen eigenen Schlüssel mit eigenem Ausgabenlimit, getrennt von dem für
Entwicklung und Messung. Offene Fragen zwischen den Projekten haben wir nicht im Chat
geklärt, sondern als Fragen und Antworten per Pull Request im dogbot-Repository.

## Ergebnis

Um 23:35 Uhr habe ich den Pull Request gemergt, der in einer Datei die Zahl der
Instanzen von 0 auf 1 setzt, und kurz danach lief WuffChat auf fruehlux, meine erste
eigene Anwendung auf der eigenen Plattform. Jede Version auf dem Cluster hat seitdem
einen Eintrag in der Git-Historie, und Starten oder Stoppen ist eine Änderung in
einer Zeile. Von außen erreichbar war WuffChat an diesem Abend noch nicht, das kam
erst mit der öffentlichen Adresse. Eine Schwachstelle hat sich in den Tagen danach
gezeigt: Der geplante Job für neue Images ist nicht zuverlässig von selbst gelaufen
und musste von Hand angestoßen werden.

![kubectl zeigt den DogBot-Pod: 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)
