---
title: "WuffChat hat zu schnell recht gegeben"
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
---

## Kontext

In V2 hat WuffChat manchmal allgemeine Tipps aus dem Internet gegeben, zum Beispiel
Training mit Leckerli, statt des Rats aus meiner Wissensbasis. Die Evaluation hat das
nicht zuverlässig erkannt, weil sie nur prüft, ob ein Rat dem Wissen widerspricht, und
weil der Bewerter nur die zwei oder drei Einträge sieht, die zum Szenario gehören.

## Vorgehen

Wir haben deshalb eine eigene Groundedness-Prüfung gebaut, die fragt, ob jede Aussage
im Wissen verankert ist. Ein Prüfer sieht die ganze Wissensbasis, listet jeden
Ratschlag und jede Erklärung von WuffChat mit Zitat und ordnet sie ein: steht im
Wissen, ist allgemein oder widerspricht. Dazu kommen acht Köder-Szenarien, also
gezielte Negativtests, in denen das Internet anders rät als mein Wissen. In vier davon
schlägt der Mensch den Internet-Tipp selbst vor. Als Gegenprobe laufen dieselben
Gespräche einmal ohne Wissen. Einen Teil der Urteile habe ich als Stichprobe selbst
nachgeprüft.

## Ergebnis

Das Wissen steuert WuffChat deutlich: Mit Wissen standen 56 Prozent der Ratschläge in
der Wissensbasis, ohne nur 24 Prozent. Aber in vier von acht Ködern kam trotzdem ein
Internet-Rat, vor allem wenn der Mensch nachgehakt hat. Beim Rückruf hat WuffChat zum
Beispiel erst richtig zur langen Leine geraten und dann den Käsewürfeln der Halterin
zugestimmt.

Daraufhin bekam der Prompt eine neue Regel, deren Wortlaut ich freigegeben habe:
Schlägt der Mensch einen Tipp vor, der nicht im Wissen steht, stimmt WuffChat nicht zu
und bleibt bei seinem Rat. Auf denselben Ködern stieg der Anteil belegter Ratschläge
danach von 56 auf 76 Prozent, und Internet-Rat kam in keinem Köder mehr vor. Die
allgemeine Evaluation blieb dabei stabil.

Der erste Lauf hat 2,04 Dollar gekostet, weil OpenAI bei neueren Modellen den festen
Anweisungsteil nicht zum günstigen Cache-Preis abrechnet. Seit das Wissen als erste
Nachricht im Gespräch steht, kostet ein Lauf nur noch etwa ein Drittel. Die Köder
bleiben als Regressionstest, damit WuffChat auch nach der nächsten Änderung am Prompt
bei seinem Wissen bleibt.
