---
title: "Mein Bewerter war strenger als ich"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "llm-as-a-judge"]
---

Ob WuffChat gut antwortet, misst ein Testset mit gut 20 Szenarien, im KI-Umfeld
Evaluation oder kurz Eval genannt. Ein Modell spielt dabei einen Hundehalter, WuffChat
antwortet, und ein zweites, stärkeres Modell prüft das Gespräch Kriterium für
Kriterium. Das Muster heißt „LLM as a Judge“, also ein Sprachmodell als Richter. Das funktioniert, aber ein Modell, das bewertet,
muss man selbst auch prüfen, und genau das war an diesem Tag dran.

## Erst einmal die Gespräche sehen

Das erste Hindernis war ganz banal: Die Zusammenfassung des Laufs in GitHub Actions
konnten wir über die Schnittstelle nicht auslesen, also auch die Gespräche nicht, die
ich prüfen wollte. Seitdem schreibt jeder Lauf den kompletten Bericht mit allen
Gesprächen zusätzlich ins Log der CI-Pipeline. Das sind Testgespräche mit simulierten Menschen, da
steht also nichts Persönliches drin.

## Zu streng, dann noch strenger

Die meisten verfehlten Kriterien betrafen gar nicht das Wissen, sondern Wiederholungen.
Ich habe mir sechs typische Fälle als Stichprobe selbst angesehen und war ehrlich gesagt überrascht:
Der Bewerter hat schon kurze Wendungen wie „Wenn du magst“ als Wiederholung gewertet,
und auch, wenn WuffChat auf eine wiederholte Frage noch einmal Nein gesagt hat.

Unser erster Versuch, das Kriterium zu schärfen, hat es noch schlimmer gemacht. Statt
11 von 20 Gesprächen sind danach 18 durchgefallen, weil die neue Formulierung
„keinen Gedanken wiederholen“ für den Bewerter noch enger war. Erst als wir
hingeschrieben haben, was ausdrücklich erlaubt ist, und nur noch fast wörtlich
wiederholte Sätze als Fehler gelten, lag das Ergebnis bei 93 statt 83 Prozent.

## Was ich daraus mitnehme

Der Bewerter ist selbst ein Stück Testinfrastruktur, und die muss man genauso
kalibrieren wie alles andere. Einem Modell zu sagen, was erlaubt ist, hat besser funktioniert, als ihm noch genauer
zu sagen, was verboten ist. Und ein einzelner Lauf schwankt um mehrere Prozentpunkte,
weil keins der Modelle immer gleich antwortet. Deshalb entscheidet das Quality Gate, also die Schwelle von 85 Prozent, an der die
CI rot wird, jetzt über zwei Läufe zusammen, und jede Änderung an einem Kriterium
bekommt eine neue Versionsnummer, damit alte und neue Zahlen nicht durcheinander
geraten.
