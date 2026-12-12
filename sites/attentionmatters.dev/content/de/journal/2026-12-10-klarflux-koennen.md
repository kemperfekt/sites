---
title: "Nicht nur wollen, sondern können"
date: 2026-12-10
draft: false
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
---

Die wichtigste Prüfung in klarflux, die Passung einer Stelle zu meinem Profil, hat bis
zum 10. Dezember vor allem eine Frage gestellt: Will ich diese Rolle? Seitdem fragt sie
auch, ob ich sie ausfüllen kann, und sie gibt kein „passt“ mehr, nur weil der Titel gut
klingt.

## Kontext

Bei der Durchsicht der Shortlist habe ich mir angesehen, warum ich Stellen ablehne, die
klarflux als passend eingestuft hatte. Die häufigsten Gründe waren fehlende Erfahrung
oder Fähigkeiten, die die Stelle zwingend voraussetzt, dann Ort, Reisen und eine fehlende
Fachdomäne. Und Stellen, die nur anhand ihres Titels als passend galten, weil es keinen
Anzeigentext gab, habe ich am seltensten behalten. Die Prüfung war also an zwei Stellen
zu großzügig: Sie kannte nur mein Rollenprofil und nicht meine Fähigkeiten, und sie hat
aus einem Titel mehr geschlossen, als darin steht.

## Vorgehen

Die naheliegende Idee wäre gewesen, dem Modell mein komplettes Erfahrungsinventar
mitzugeben. Das sind aber rund 70.000 Zeichen pro Aufruf, voller Details, die für diese
Frage keine Rolle spielen. Wir haben stattdessen einen kurzen Abschnitt in meinem
Profil angelegt, in drei Gruppen: was ich kann, was ich gerade aufbaue und was mir fehlt.
Den habe ich selbst geprüft und freigegeben, und er liegt nur im Profil, nicht im
Repository. Fordert eine Anzeige etwas zwingend und zentral, das mir fehlt, passt die
Stelle nicht. Wünschenswertes oder Lernbares schließt dagegen nie aus, und aus Wörtern
wie „Senior“ oder „Lead“ allein zieht das Modell keine Schlüsse.

Dass ein Titel allein nie für „passt“ reicht, ist eine Regel und keine Einschätzung,
deshalb setzt sie zusätzlich der Code durch: Kommt ohne Anzeigentext trotzdem „passt“
zurück, macht der Code daraus „unsicher“. Die Entscheidung haben wir in ADR-0033
festgehalten, weil sie die bisherige, bewusst großzügige Linie ablöst. Und weil ein
geändertes Profil sonst nur für neue Stellen gelten würde, werden offene Stellen danach
einmal neu bewertet.

## Ergebnis

Der Testsatz wurde dafür gezielt erweitert, unter anderem um Stellen, denen eine
zwingende Anforderung fehlt, und um Stellen mit nur wünschenswerten Anforderungen. In
zehn Läufen hat der neue Prompt keine einzige passende Stelle verloren, und das Quality
Gate misst ab jetzt gegen diese neue Baseline. Für mich bedeutet das eine Shortlist, die
näher an dem ist, was ich realistisch bekommen kann, und weniger Stellen, die ich erst
beim Lesen aussortieren muss.
