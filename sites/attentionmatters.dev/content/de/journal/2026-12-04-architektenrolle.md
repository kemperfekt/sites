---
title: "Vom Handwerker zum Architekten"
description: "Warum ich in fruehlux vom Entwickler im Dialog zum Architekten mit KI-Agenten wurde (Agentic Engineering), und wie ich trotzdem die Kontrolle behalte."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
---

## Kontext

Wer jeden Schritt freigibt, wird selbst zum Engpass. In fruehlux habe ich bisher wie ein Full-Stack-Entwickler im Dialog gearbeitet: jede Technologie erst verstehen, jeden Schritt mit Claude besprechen, jeden Pull Request selbst lesen und mergen. So ist das Fundament entstanden, und ich habe viel gelernt. Mit der Zeit wartete aber jeder Schritt auf mich, und zugegebenermaßen habe ich viele Details freigegeben, die ich gar nicht beurteilen konnte. Das war keine echte Kontrolle, sondern ein Gefühl davon.

## Vorgehen

Ich arbeite deshalb jetzt wie ein Architekt mit eigenem Entwicklungsteam, und dieses Team sind KI-Agenten. Ich entscheide, was gebaut wird und warum, setze pro Story Ziel und Rahmen und beurteile das Ergebnis. Wie gebaut wird, entscheiden die Agenten. Die Arbeitsweise heißt Agentic Engineering und steht in [ADR-0013](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md).

Kontrolle heißt nun, den Rahmen zu gestalten statt Zeilen zu lesen. Die CI prüft jede Änderung mit Sicherheitschecks, Infrastruktur ändert sich nur über die Pipeline, und ein Budget-Alarm begrenzt die Kosten. Weil auch ein guter Rahmen Lücken hat, vergleicht eine Drift-Prüfung Code und Wirklichkeit, und jede Woche bekomme ich eine kurze Zusammenfassung.

Viele Risiken kenne ich heute noch nicht, also gilt eine Sorgfaltspflicht: Jede Änderung, die Betriebsrisiko, Kosten, Angriffsfläche oder Wartungsaufwand spürbar erhöht oder schwer umkehrbar ist, muss gemeldet werden und wartet auf meine Entscheidung. Vor jeder neuen Technologie muss ich vier Fragen beantworten können: Welches Problem löst sie, warum sie und nicht die Alternative, was sind Stärken und Schwächen, und was geht typischerweise schief?

## Ergebnis

Das Tempo hängt nicht mehr an meiner freien Zeit, und Vorhaben, die früher zu groß gewesen wären, werden machbar. Leichter ist die Rolle dadurch nicht: Den Rahmen zu gestalten, verlangt mehr als jeden Schritt abzunicken, und meine Vorgaben müssen präziser werden, weil ein Agent genau das baut, was dort steht.

An einer Stelle hinkt das Bild vom Architekten: Auf dem Bau verlässt er sich auf Meister mit Gesellenbrief. KI-Agenten haben keinen, deshalb ersetzen automatische Prüfungen hier das Vertrauen in die Ausbildung.

**Was ich daraus mitnehme:** Beim Agentic Engineering verschiebt sich Kontrolle vom Code-Review zu Guardrails: CI als {{< g "quality-gate" >}}Quality Gate{{< /g >}}, Infrastruktur nur über die Pipeline, Drift-Erkennung, Budget-Alarme und eine Meldepflicht für Risiken. Die eigene Aufgabe wird Architektur und Product Ownership, und die Qualität der Vorgaben bestimmt die Qualität des Ergebnisses.
