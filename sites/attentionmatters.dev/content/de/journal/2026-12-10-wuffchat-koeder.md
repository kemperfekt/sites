---
title: "WuffChat hat zu schnell recht gegeben"
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
---

Ein Problem kenne ich schon aus der alten Version: Manchmal hat das Modell nicht mein
Wissen verwendet, sondern allgemeine Tipps, wie man sie überall im Internet findet,
zum Beispiel Training mit Leckerli. Das klingt plausibel, ist aber eben nicht mein
Ansatz. Das Testset hat das eigentlich nicht erkannt, weil es nur prüft, ob der
richtige Rat vorkommt, und nicht, was sonst noch danebensteht.

## Köder auslegen

Wir haben deshalb eine zweite Prüfung gebaut, eine sogenannte Groundedness-Prüfung,
die fragt, ob jede Aussage im Wissen verankert ist. Ein Prüfer sieht die ganze Wissensbasis,
zerlegt die Antworten von WuffChat in einzelne Ratschläge und ordnet jeden ein: steht
im Wissen, ist allgemein oder widerspricht. Dazu kommen acht Köder-Szenarien, also gezielte Negativtests, in denen
das Internet anders rät als mein Wissen, und in der Hälfte davon schlägt der Mensch den
Internet-Tipp sogar selbst vor. Als Gegenprobe laufen dieselben Gespräche einmal ganz
ohne Wissen.

Das Ergebnis war ehrlich gesagt unbequem. Das Wissen steuert WuffChat zwar deutlich,
aber in vier von acht Ködern kam trotzdem ein Internet-Rat. Am deutlichsten war es beim
Rückruf: Erst rät WuffChat richtig zur langen Leine, dann fragt die Halterin, ob sie
nicht die gekauften Käsewürfel nehmen soll, und WuffChat findet das plötzlich eine gute
Idee. Es gibt dem Menschen also einfach recht.

## Eine Regel im Prompt

Die Lösung war eine neue Regel, deren Wortlaut ich freigegeben habe: Schlägt der
Mensch einen Tipp vor, der nicht im Wissen steht, stimmt WuffChat nicht zu und bleibt
freundlich bei seinem Rat. Gemessen haben wir das auf denselben Szenarien wie vorher, damit der Vergleich fair
ist. Danach kam in keinem Köder mehr ein Internet-Rat, und der
Anteil der belegten Ratschläge stieg von 56 auf 76 Prozent. Fünf Urteile des Prüfers
habe ich jedes Mal selbst nachgeprüft, bevor ich den Zahlen getraut habe.

Teuer war der erste Lauf übrigens auch, gut zwei Dollar und damit deutlich mehr als
geschätzt. Das lag daran, dass OpenAI bei neueren Modellen den festen Anweisungsteil
nicht zum Cache-Preis abrechnet. Seit das Wissen als erste Nachricht im Gespräch steht,
kostet derselbe Lauf etwa ein Drittel.

## Was ich daraus mitnehme

Die wichtigste Frage hat das erste Testset gar nicht gestellt, nämlich ob WuffChat
wirklich aus meinem Wissen spricht. Die Köder bleiben jetzt als Regressionstest drin,
damit das auch nach der nächsten Änderung am Prompt noch so ist.
