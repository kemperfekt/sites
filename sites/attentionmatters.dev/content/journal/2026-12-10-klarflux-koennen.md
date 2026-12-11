---
title: "Nicht nur: Will ich das? Sondern auch: Kann ich das?"
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "evaluation", "adr", "hypothese"]
---

Seit dem 27. November urteilt ein Modell, ob eine Stelle zu meinem Rollenprofil
passt. Nach zwei Wochen zeigen meine eigenen Urteile: Das trennt kaum. Viele Stellen
mit *passt* habe ich trotzdem aussortiert. Heute bekommt der Rollen-Fit deshalb eine
zweite Frage.

## Wollen reicht nicht

Das Rollenprofil beschreibt, was ich will. Ob ich eine Rolle auch ausfüllen kann,
fragte niemand. Die häufigsten Gründe, eine *passt*-Stelle abzulehnen, waren genau
das: fehlende Erfahrung in einem Fachgebiet, einer Plattform oder einer Branche. Und
ein Titel, der einem Beispiel im Profil ähnelte, reichte für *passt*, auch wenn über
die Anforderungen nichts bekannt war.

Jetzt gibt es im Profil einen Abschnitt zu Fähigkeiten: was ich kann, was ich gerade
aufbaue und was mir fehlt, abgeleitet aus meinem Erfahrungsinventar und von mir
freigegeben
([ADR-0033](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0033-role-fit-judges-ability.md)).
Macht eine Stelle etwas zur zentralen Pflicht, das dort als fehlend steht, passt sie
nicht. Wünschenswertes und was sich im Job lernen lässt, zählt nie dagegen. Und eine
Stelle ohne Text ist nie *passt*, das erzwingt der Code nach der Antwort des Modells.
So sehe ich am Etikett, wie wenig über eine Stelle bekannt ist.

## Erst messbar machen

Eine strengere Prüfung sortiert mehr aus, und eine fälschlich aussortierte Stelle
kostet mehr als eine fälschlich behaltene. Deshalb kam gestern zuerst die Messung:
Der Workflow, der die KI-Schritte an einem Testset bewertet, lässt jeden Schritt
dreimal laufen und vergleicht den Median mit dem Stand auf `main`, statt eine feste
Schwelle aus einem einzigen Lauf zu nehmen. Fehlende Antworten zählen getrennt von
falschen. Heute bekam das Testset vier Fälle für fehlende Fähigkeiten und die
erfundene Testperson ein eigenes Fähigkeitsprofil.

Am selben Tag kamen ein Monatsbudget für KI-Aufrufe, nach dem ein Lauf weiter Stellen
sammelt, aber kein Modell mehr fragt, und Schutz gegen Anweisungen, die jemand in eine
Stellenanzeige schreibt. Jeder Stellentext ist für das Modell jetzt ausdrücklich
fremder Inhalt, nie eine Anweisung.

## Was ich daraus mitnehme

Die Antriebe bleiben die Grundlage, sie sollen auch Rollen finden, nach denen ich nie gesucht
hätte. Aber was ich will, ist nur die halbe Frage. Erst zusammen mit dem, was ich
kann, sagt der Rollen-Fit, ob sich ein Blick auf die Stelle lohnt.
