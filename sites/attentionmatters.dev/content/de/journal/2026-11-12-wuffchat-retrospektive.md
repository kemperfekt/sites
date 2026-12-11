---
title: "Erst die Retrospektive, dann der Neubau"
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "retrospektive", "lessons-learned"]
---

WuffChat ist nicht mein erster Versuch, einen Hund im Chat sein Verhalten erklären zu
lassen. Bevor ich im November noch einmal neu angefangen habe, habe ich deshalb erst
einmal eine ehrliche Retrospektive geschrieben, also aufgeschrieben, was bei den
bisherigen Anläufen eigentlich passiert ist und was ich daraus lerne.

## Zwei Anläufe

Die Version von 2025 lief tatsächlich in Produktion. Der Gesprächsablauf war aber fest
im Code verdrahtet, als Zustandsmaschine mit vorgegebenen Schritten, und das Wissen kam
per Suche aus einer Vektordatenbank. Sobald eine Antwort nicht zum erwarteten Schritt
gepasst hat, hat sich der Bot im Kreis gedreht. Im Sommer habe ich dann versucht, das
mit einer selbst gebauten Agenten-Architektur zu lösen, mit Zielen und Annahmen über
den Hund. Der Agent hat Name, Rasse und Anliegen zwar richtig erkannt, die Ziele aber
nie als erledigt markiert, und deshalb hat er immer wieder nach denselben Dingen
gefragt. Nach mehreren Runden Debugging habe ich den Versuch abgebrochen, und Ende 2025
habe ich die alte Version aus Kostengründen abgeschaltet.

## Was in der Retrospektive steht

Beim Aufschreiben ist mir einiges klarer geworden. Der API-Schlüssel stand im
Frontend, war also im Grunde öffentlich. Getestet hatte das Ganze nur ich selbst, und
es gab zwar Unit-Tests für den Code, aber keine Messung, ob eine Änderung die Antworten
besser gemacht hat. Das habe ich nur gefühlt. Die
[Retrospektive](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2)
steht jetzt im README, und aus den Lessons Learned sind die Leitplanken für den
Neubau entstanden, jede als eigene Architekturentscheidung (ADR): Das Modell führt das
Gespräch, der Code setzt nur harte Grenzen, es gibt kein selbst gebautes
Agenten-Framework, Schlüssel liegen nur auf dem Server, und vor allem gibt es ein
Testset als Qualitätsmaßstab.

## Was ich daraus mitnehme

Ehrlich gesagt war das Aufschreiben unangenehmer als das Programmieren, weil man sich
dabei die eigenen Umwege noch einmal anschauen muss. Aber es hat sich gelohnt, denn
jede Leitplanke für den Neubau geht auf einen konkreten Fehler zurück, und wenn eine
davon später im Weg steht, weiß ich wenigstens, warum sie da ist.
