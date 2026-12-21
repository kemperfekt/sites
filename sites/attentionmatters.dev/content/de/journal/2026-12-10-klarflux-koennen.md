---
title: "Nicht nur wollen, sondern können"
description: "Wie klarflux bei der Passung einer Stelle jetzt auch Fähigkeiten prüft, per kurzem Kompetenzprofil im Prompt und einer Regel im Code."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "prompt", "evaluation", "jobsuche"]
---

## Kontext

Eine Stelle, die gut klingt, ist noch keine Stelle, die ich ausfüllen kann. Ein guter Bergführer fragt deshalb nicht nur, welche Tour jemand gehen möchte, sondern auch nach Kondition und Ausrüstung. Die Passungsprüfung in klarflux hat bis zum 10. Dezember vor allem gefragt, ob ich eine Rolle will. Bei der Durchsicht der Shortlist habe ich mir deshalb angesehen, warum ich Stellen ablehne, die als passend galten. Am häufigsten fehlte Erfahrung, die die Stelle zwingend voraussetzt, und Stellen, die nur anhand ihres Titels als passend galten, habe ich am seltensten behalten. Die Prüfung war also an zwei Stellen zu großzügig.

## Vorgehen

Naheliegend wäre gewesen, dem Modell mein komplettes Erfahrungsinventar mitzugeben. Das sind aber rund 70.000 Zeichen pro Aufruf, voller Details, die für diese Frage keine Rolle spielen. Wir haben stattdessen einen kurzen Steckbrief in meinem Profil angelegt, so wie ihn auch ein Bergführer vor der Tour abfragt, in drei Gruppen: was ich kann, was ich gerade aufbaue und was mir fehlt. Ich habe ihn selbst geprüft und freigegeben, und er liegt nur im Profil, nicht im Repository.

Fordert eine Anzeige etwas zwingend und zentral, das mir fehlt, passt die Stelle nicht. Wünschenswertes oder Lernbares schließt dagegen nie aus, und aus Wörtern wie „Senior“ oder „Lead“ allein zieht das Modell keine Schlüsse. Dass ein Titel allein nie für „passt“ reicht, ist eine Regel und keine Einschätzung, deshalb setzt sie zusätzlich der Code durch: Kommt ohne Anzeigentext trotzdem „passt“ zurück, macht der Code daraus „unsicher“. Die Entscheidung steht in ADR-0033, weil sie die bisherige, bewusst großzügige Linie ablöst.

## Ergebnis

Der Testsatz wurde gezielt um Stellen mit fehlender Pflichtanforderung und um Stellen mit nur wünschenswerten Anforderungen erweitert. In zehn Läufen hat der neue Prompt keine passende Stelle verloren, und das {{< g "quality-gate" >}}Quality Gate{{< /g >}} misst ab jetzt gegen diese neue Baseline. Offene Stellen wurden danach einmal neu bewertet. Die Shortlist liegt damit näher an dem, was ich realistisch bekommen kann.

An einer Stelle hinkt das Bild vom Bergführer: Er sieht seine Gruppe vor sich. Das Modell kennt mich nur aus dem kurzen Steckbrief, den ich selbst geprüft und freigegeben habe.

**Was ich daraus mitnehme:** Ein kurzes, kuratiertes Kompetenzprofil im Prompt wirkt besser als das ganze Erfahrungsinventar, weil Context Engineering die Frage schärft statt sie zu verwässern. Was eine feste Regel ist, gehört als Guardrail in den Code und nicht nur in den Prompt, und jede Prompt-Änderung braucht erweiterte Testfälle und eine neue Baseline.
