---
title: "Mein Bewerter war strenger als ich"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
---

## Kontext

Ob WuffChat gut antwortet, misst eine Evaluation mit gut 20 Szenarien. Ein Modell
spielt dabei einen Hundehalter, WuffChat antwortet, und ein zweites, stärkeres Modell
prüft das Gespräch Kriterium für Kriterium. Das Muster heißt „LLM as a Judge“, also
ein Sprachmodell als Richter. Bevor ich den Zahlen traue, wollte ich aber wissen, ob
der Richter so urteilt wie ich.

## Vorgehen

Zuerst mussten wir die Gespräche überhaupt sehen können, denn die Zusammenfassung
eines Laufs in GitHub Actions war über die Schnittstelle nicht lesbar. Seitdem
schreibt jeder Lauf den ganzen Bericht zusätzlich ins Log. Dann habe ich als
Stichprobe sechs typische Fälle selbst bewertet, in denen der Bewerter eine
Wiederholung angekreidet hatte. Meine Einschätzung war: Nur ein fast wörtlich
wiederholter Satz ist ein Fehler, kurze Wendungen wie „Wenn du magst“ sind es nicht.
Mit dieser Vorgabe haben wir das Kriterium in zwei Schritten neu formuliert.

## Ergebnis

Der erste Versuch, „keinen Gedanken wiederholen“, hat den Bewerter noch strenger
gemacht: 18 statt 11 von 20 Gesprächen sind an dem Kriterium gescheitert. Erst als
das Kriterium ausdrücklich nennt, was erlaubt ist, stieg das Ergebnis von 83 auf 93
Prozent. Dabei hat sich außerdem gezeigt, dass ein einzelner Lauf um mehrere
Prozentpunkte schwankt. Deshalb fasst das Quality Gate, also die Schwelle von 85
Prozent, an der die CI rot wird, jetzt zwei Läufe zusammen, und die Grenzfälle wie der
Notfall für den Tierarzt müssen in jedem Lauf bestehen. Jede Änderung am Testset
bekommt eine eigene Versionsnummer, damit alte und neue Zahlen nicht vermischt werden.
