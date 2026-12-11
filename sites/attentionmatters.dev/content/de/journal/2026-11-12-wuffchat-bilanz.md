---
title: "Erst die Bilanz, dann der Neubau"
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "retrospektive", "agentic-engineering"]
---

WuffChat ist nicht mein erster Versuch, einen Hund im Chat sein Verhalten erklären zu
lassen. Bevor ich im November noch einmal neu angefangen habe, habe ich mir deshalb
erst einmal ehrlich aufgeschrieben, was bei den bisherigen Anläufen eigentlich
passiert ist.

## Zwei Anläufe

Die Version von 2025 lief tatsächlich im Netz. Das Gespräch folgte aber festen
Schritten im Code, also einer Zustandsmaschine, und das Wissen kam aus einer
Vektordatenbank. Sobald eine Antwort nicht zum erwarteten Schritt gepasst hat, hat
sich der Bot im Kreis gedreht. Im Sommer habe ich dann versucht, das mit einer selbst
gebauten Agenten-Logik zu lösen, mit Zielen und Annahmen über den Hund. Der Agent hat
Name, Rasse und Anliegen zwar richtig erkannt, die Ziele aber nie als erledigt
markiert, und deshalb hat er immer wieder nach denselben Dingen gefragt. Nach
mehreren Runden Fehlersuche habe ich den Versuch abgebrochen, und Ende 2025 habe ich
die alte Version aus Kostengründen abgeschaltet.

## Was in der Bilanz steht

Beim Aufschreiben ist mir einiges klarer geworden. Der API-Schlüssel stand im
Frontend, war also im Grunde öffentlich. Getestet hatte das Ganze nur ich selbst, und
ob eine Änderung die Antworten besser gemacht hat, habe ich nie gemessen, sondern nur
gefühlt. Die
[Bilanz](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2) steht
jetzt im README, und daraus sind die Leitplanken für den Neubau entstanden: Das Modell
führt das Gespräch, der Code setzt nur harte Grenzen, es gibt kein selbst gebautes
Agenten-Framework, Schlüssel liegen nur auf dem Server, und vor allem gibt es ein
Testset als Maßstab.

## Was ich daraus mitnehme

Ehrlich gesagt war das Aufschreiben unangenehmer als das Programmieren, weil man sich
dabei die eigenen Umwege noch einmal anschauen muss. Aber es hat sich gelohnt, denn
jede Leitplanke für den Neubau geht auf einen konkreten Fehler zurück, und wenn eine
davon später im Weg steht, weiß ich wenigstens, warum sie da ist.
