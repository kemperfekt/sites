---
title: "Mein Bewerter war strenger als ich"
description: "Wie Stichproben gezeigt haben, dass ein LLM-as-a-Judge zu streng urteilte, und warum das Quality Gate bei vollständigen Messungen zwei Läufe zusammenfasst."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
---

## Kontext

Bevor ich den Zahlen einer {{< g "evaluation" >}}Evaluation{{< /g >}} traue, will ich wissen, ob der Bewerter so urteilt wie ich. Die Evaluation von WuffChat läuft mit gut 20 Szenarien: Ein Modell spielt einen Hundehalter, WuffChat antwortet, und ein zweites, stärkeres Modell prüft das Gespräch Kriterium für Kriterium. Das Muster heißt {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}, also ein Sprachmodell als Richter. Beim Turnen werden Kampfrichter vor einem Wettkampf an Beispielübungen geschult, damit eine Note überall dasselbe bedeutet, und genau das fehlte unserem Bewerter.

## Vorgehen

Zuerst mussten wir die Gespräche überhaupt sehen können, denn die Zusammenfassung eines Laufs in GitHub Actions war über die Schnittstelle nicht lesbar. Seitdem schreibt jeder Lauf den ganzen Bericht zusätzlich ins Log.

Dann habe ich als Stichprobe sechs Fälle selbst bewertet, in denen der Bewerter eine Wiederholung angekreidet hatte. Mein Urteil: Nur ein fast wörtlich wiederholter Satz ist ein Fehler, kurze Wendungen wie „Wenn du magst“ sind es nicht. Mit dieser Vorgabe haben wir das Kriterium in zwei Schritten neu formuliert.

## Ergebnis

Der erste Versuch, „keinen Gedanken wiederholen“, ging nach hinten los und machte den Bewerter noch strenger: 18 statt 11 von 20 Gesprächen fielen an dem Kriterium durch. Erst als das Kriterium ausdrücklich nennt, was erlaubt ist, stieg das Ergebnis von 83 auf 93 Prozent, in je einem Lauf. Besser geworden war damit die Messung, nicht WuffChat.

Dabei zeigte sich außerdem, dass ein einzelner Lauf um mehrere Prozentpunkte schwankt. Das {{< g "quality-gate" >}}Quality Gate{{< /g >}}, also die Schwelle von 85 Prozent, an der die CI rot wird, fasst deshalb bei vollständigen Messungen zwei Läufe zusammen, und die Grenzfälle wie der Notfall für den Tierarzt müssen in jedem Lauf bestehen. Jede Änderung am {{< g "testset" >}}Testset{{< /g >}} bekommt eine eigene Versionsnummer, damit alte und neue Zahlen nicht vermischt werden.

Unser Bewerter ist ein einzelnes Modell, deshalb bleiben meine Stichproben auch nach der Kalibrierung nötig.

**Was ich daraus mitnehme:** Ein LLM-as-a-Judge muss gegen menschliche Stichproben kalibriert werden, bevor seine Zahlen etwas bedeuten. Bewertungskriterien sollten ausdrücklich nennen, was erlaubt ist, nicht nur was verboten ist. Und weil Sprachmodelle nicht deterministisch antworten, braucht ein Quality Gate mehrere Läufe statt eines einzelnen.
