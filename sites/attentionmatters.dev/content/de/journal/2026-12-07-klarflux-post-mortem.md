---
title: "Ein Post-Mortem über technische Schulden"
description: "Ein Post-Mortem zu 13 Pull Requests für ein kleines Feature, und warum KI-Agenten ohne Regel keine Schulden abbauen."
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "technische-schulden"]
---

## Kontext

Eigentlich sollte klarflux nur eine kleine Prüfung dazulernen: die Muss-Kriterien einer Anzeige mit meinen No-Gos abgleichen, etwa viel Reisen. Am Ende des Tages waren es 13 Pull Requests in etwa vier Stunden, ich hatte den Überblick verloren, und eine Abweichung vom Akzeptanzkriterium war gemergt, ohne dass ich darüber entschieden hatte. Kaputt war nichts, aber der Tag war mir ein [Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md) wert.

## Vorgehen

Im {{< g "post-mortem" >}}Post-Mortem{{< /g >}} haben wir die Ursache gesucht und nicht einen Schuldigen. Jeder KI-Schritt in klarflux war in einer eigenen Agenten-Session entstanden, jeweils als Kopie des vorherigen. Das Lesen der Texte, das Bilden der Stapel und das Auswerten der Antworten gab es dadurch bis zu viermal, und zwei Module hatten über 600 Zeilen. Ein fünfter Schritt musste also überall etwas anfassen. Ein Code-Review vier Tage vorher hatte genau das gefunden, aber bei der Planung hat es niemand berücksichtigt.

Ich war davon ausgegangen, dass regelmäßiges Aufräumen vereinbart ist, und das war es nicht. Es war wie in einer WG ohne Putzplan: Niemand ist schuld, jeder stellt sein Geschirr nur kurz ab, und irgendwann ist kein Teller mehr sauber. Agenten haben kein Gefühl für Zeit, aber sie können messen, wie viel Code eine Änderung berührt. Wir hatten sie nur nie darum gebeten.

## Ergebnis

Jede Story bekommt jetzt vorab eine Größe von S bis XL, gemessen am Code, den sie berührt. Eine Abweichung vom Akzeptanzkriterium ist eine Frage an mich, bevor der Pull Request entsteht. Es arbeitet immer nur eine Session gleichzeitig, und sie startet mit nichts als einer Issue-Nummer, sodass ich keine Prompts mehr zwischen Chats kopiere. Zusätzlich meldet die CI Module mit mehr als 300 Zeilen, damit ich es merke, wenn eine Regel untergeht.

An einer Stelle hinkt das Bild von der WG: Dort sieht jeder den Abwasch. Im Code fallen die Schulden erst auf, wenn eine Änderung überall etwas anfassen muss, und deshalb misst die CI sie jetzt.

**Was ich daraus mitnehme:** Beim Agentic Engineering bauen KI-Agenten technische Schulden nur ab, wenn Refactoring ausdrücklich in ihren Regeln steht. Was ein erfahrenes Team nebenbei tut, muss hier Regel und Messung sein: Story-Größen nach berührtem Code, Grenzen für Modulgrößen in der CI und eine klare Eskalation bei Abweichungen vom Akzeptanzkriterium.
