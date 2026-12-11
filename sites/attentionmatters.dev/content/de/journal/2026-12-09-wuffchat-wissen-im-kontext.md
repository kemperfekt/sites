---
title: "Das ganze Wissen auf einmal"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr"]
---

## Kontext

Eine Leitplanke für V3 war, im MVP keine Vektordatenbank zu verwenden. Offen war aber
noch, wie WuffChat dann an sein Wissen kommt: Entweder liest das Modell bei jeder
Antwort die ganze Wissensbasis mit, oder es schlägt einzelne Einträge gezielt über ein
Werkzeug nach, ähnlich wie bei Retrieval-Augmented Generation, kurz RAG.

## Vorgehen

Wir haben das in einem Spike geklärt, also einem kurzen Experiment, das nur diese eine
Frage beantworten soll. Variante A bekommt die ganze Wissensbasis mit etwa 52.000
Tokens in die Anweisungen. Variante B sieht nur ein Verzeichnis der 58 Einträge und
holt sich die passenden über zwei Werkzeuge. Beide liefen zweimal auf 15 Szenarien
aus dem Testset, und wir haben Qualität, Antwortzeit und Kosten pro Gespräch
gemessen.

## Ergebnis

Die Qualität war im Rahmen der Schwankung gleich, 57 und 56 Prozent gegenüber 58 und
51 Prozent. Variante A hat im Median nach knapp zwei Sekunden geantwortet, Variante B
erst nach etwa 3,7 Sekunden, weil sie für jede Antwort ein bis zwei zusätzliche
Runden zum Nachschlagen braucht. Die Kosten lagen dank Prompt-Cache bei beiden um zwei
Cent pro Gespräch. Der Cache hält allerdings nur wenige Minuten, sodass bei wenig
Betrieb fast jedes Gespräch mit einem teureren ersten Aufruf von etwa vier Cent
beginnt.

Entschieden haben wir uns für Variante A
([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)),
weil sie schneller ist und ohne Code zum Nachschlagen auskommt, den man pflegen
müsste. In der Entscheidung steht auch, wann wir sie wieder prüfen: wenn die
Wissensbasis über etwa 100.000 Tokens wächst.
