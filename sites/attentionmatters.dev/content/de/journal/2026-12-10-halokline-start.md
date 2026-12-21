---
title: "Erst die Spielregeln, dann das Modell"
description: "Warum das Forschungsprojekt halokline zu lokalen Sprachmodellen mit Definition of Ready, Reproduzierbarkeit und Teach-back startet statt mit einem Benchmark."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["halokline"]
tags: ["halokline", "forschung", "llm", "governance", "lernen"]
---

## Kontext

Ein schneller Benchmark verführt zu Aussagen, die der Versuch nicht hergibt. Im Sport stehen die Regeln deshalb vor dem Anpfiff fest, sonst gewinnt, wer sie während des Spiels ändert. halokline ist mein Forschungsprojekt zu Sprachmodellen: wie man sie auswählt, lokal betreibt, anpasst, bewertet und in Anwendungen einbindet. Aus meinen anderen Projekten wusste ich, dass Regeln, die nicht von Anfang an im Repository stehen, später mühsam nachgezogen werden. Bei Forschung kommt hinzu, dass Ergebnisse nur etwas wert sind, wenn man sie wiederholen kann. Gearbeitet wird zunächst auf vorhandener Hardware, einem Apple M1 mit 16 GB Arbeitsspeicher.

## Vorgehen

Wir haben deshalb am 10. Dezember die Spielregeln geschrieben, noch vor dem ersten Experiment. halokline übernimmt die gemeinsame Qualitätsbasis meiner Projekte, angepasst an Forschung: Die Qualitätsziele sind Sicherheit und Herkunft von Modellen und Daten, Reproduzierbarkeit, Modellqualität, Ressourcenverbrauch und Austauschbarkeit.

Experimente haben eine eigene Definition of Ready, also eine klare Frage, eine vorher festgelegte Bewertungsmethode, geklärte Datenrechte und Ressourcengrenzen. Die Definition of Done verlangt, dass Konfiguration, Modellversion, Datenherkunft und Umgebung dokumentiert sind, und auch gescheiterte Versuche bleiben erhalten. Leistungsziele kommen erst, wenn eine gemessene Baseline existiert.

Anders als in den anderen Projekten wird hier nichts automatisch gemergt. Gearbeitet wird in wöchentlichen Sprints, und am Ende steht ein Review mit Teach-back, bei dem ich das Gelernte selbst erkläre und auf eine neue Aufgabe übertrage. Technisch fertig und verstanden werden dabei bewusst getrennt betrachtet, weil das eine das andere nicht beweist.

## Ergebnis

Das Repository enthält jetzt Arbeitsanweisungen für die Agenten, die übernommene Qualitätsbasis mit ihren Abweichungen und eine Forschungsagenda. Die eigentliche Forschungsfrage ist noch offen, und das ist Absicht: Sie soll gewählt werden, statt sich aus dem ersten verfügbaren Modell zu ergeben. Der erste Sprint legt die Frage fest, misst eine lokale Baseline mit einer per {{< g "adr" >}}ADR{{< /g >}} gewählten Laufzeitumgebung und richtet erste Prüfungen in der CI ein.

An einer Stelle hinkt das Bild: Im Sport gelten die Regeln für Jahre. Bei halokline dürfen sie sich per ADR ändern, nur nicht während eines laufenden Experiments.

**Was ich daraus mitnehme:** Experimente mit Sprachmodellen brauchen vor dem ersten Lauf eine Definition of Ready mit Forschungsfrage und Evaluationsmethode, sonst bestimmt das Modell die Frage. Reproduzierbarkeit (Modellversion, Konfiguration, Datenherkunft) und dokumentierte Fehlschläge sind die Basis jeder belastbaren Aussage, und Teach-back trennt Fertigstellen von Verstehen.
