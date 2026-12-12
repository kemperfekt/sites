---
title: "halokline startet mit Spielregeln statt mit einem Modell"
date: 2026-12-10
draft: false
projects: ["halokline"]
tags: ["halokline", "forschung", "llm", "governance", "lernen"]
---

halokline ist mein Forschungsprojekt zu Sprachmodellen: wie man sie auswählt, lokal
betreibt, anpasst, bewertet und in Anwendungen einbindet. Seit dem 10. Dezember stehen
im Repository die Spielregeln, und zwar ganz bewusst noch vor dem ersten Experiment.

## Kontext

Bei meinen anderen Projekten habe ich gelernt, dass Regeln, die nicht von Anfang an im
Repository stehen, später mühsam nachgezogen werden müssen. Bei einem Forschungsprojekt
kommt noch etwas dazu: Ergebnisse sind nur etwas wert, wenn man sie wiederholen und
nachvollziehen kann. Und es gibt die Versuchung, mit einem schnellen Benchmark
anzufangen und daraus Aussagen abzuleiten, die der Versuch gar nicht hergibt. Gearbeitet
wird zunächst auf vorhandener Hardware, einem Apple M1 mit 16 GB Arbeitsspeicher, ohne
neue bezahlte Ressourcen.

## Vorgehen

halokline übernimmt die gemeinsame Qualitätsbasis meiner Projekte, aber angepasst an
Forschung. Die Qualitätsziele sind deshalb andere als bei einer Anwendung: Sicherheit und
Herkunft von Modellen und Daten, Reproduzierbarkeit, Modellqualität,
Ressourcenverbrauch wie Antwortzeit und Speicher, und Austauschbarkeit. Für
Experimente gilt eine eigene Definition of Ready, also die Bedingungen, bevor die Arbeit
beginnt: eine klare Frage, eine vorher festgelegte Bewertungsmethode, Datenrechte und
Ressourcengrenzen. Und eine eigene Definition of Done: Konfiguration, Modellversion,
Datenherkunft und Umgebung sind dokumentiert, und auch gescheiterte Versuche bleiben
erhalten. Leistungsziele werden erst festgelegt, wenn eine gemessene Baseline existiert,
und aus lokalen Experimenten allein wird keine Produktionsreife abgeleitet.

Anders als bei den anderen Projekten wird hier nichts automatisch gemergt, jede Änderung
braucht meine Freigabe. Gearbeitet wird in wöchentlichen Sprints mit einem Backlog in
GitHub-Issues, und am Ende jedes Sprints steht ein Review mit einer
Architektur-Durchsprache und einem Teach-back, bei dem ich das Gelernte selbst erkläre und
auf eine neue Aufgabe übertrage. Ob ich etwas technisch fertiggestellt habe und ob ich es
verstanden habe, wird dabei bewusst getrennt betrachtet, weil das eine das andere nicht
beweist.

## Ergebnis

Das Repository enthält jetzt Arbeitsanweisungen für die Agenten, den Ablauf, die
übernommene Qualitätsbasis mit ihren Abweichungen, die Qualitätsziele und eine
Forschungsagenda. Die Forschungsfrage selbst ist ehrlich gesagt noch offen, und das ist
Absicht: Sie wird gemeinsam ausgewählt, statt sich aus dem ersten verfügbaren Modell zu
ergeben. Für den ersten Sprint stehen drei Dinge an: die Frage festlegen, eine erste
lokale Baseline mit einer per ADR gewählten Laufzeitumgebung messen und die ersten
Qualitätsprüfungen in der CI einrichten.
