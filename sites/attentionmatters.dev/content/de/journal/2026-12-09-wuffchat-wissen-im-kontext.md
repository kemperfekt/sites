---
title: "Das ganze Wissen auf einmal"
description: "Ein Spike vergleicht Wissen im Kontext mit Nachschlagen per Tool (ähnlich RAG): gleiche Qualität, halbe Antwortzeit."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
---

## Kontext

Ohne Vektordatenbank im MVP war offen, wie WuffChat an sein Wissen kommt. Entweder liest das Modell bei jeder Antwort die ganze Wissensbasis mit, oder es schlägt einzelne Einträge gezielt über ein Werkzeug nach, ähnlich wie bei Retrieval-Augmented Generation, kurz RAG. Im Bild einer Küche: Entweder liegt das ganze Kochbuch aufgeschlagen neben dem Herd, oder für jedes Gericht geht jemand ins Archiv und holt das passende Rezept.

## Vorgehen

Wir haben das in einem {{< g "spike" >}}Spike{{< /g >}} geklärt, also einem kurzen Experiment mit festem Zeitrahmen für genau diese eine Frage. Variante A bekommt die ganze Wissensbasis mit etwa 52.000 Tokens in die Anweisungen. Variante B sieht nur ein Verzeichnis der 58 Einträge und holt sich die passenden über zwei Werkzeuge. Beide liefen zweimal auf 15 Szenarien aus dem {{< g "testset" >}}Testset{{< /g >}}, und wir haben Qualität, Antwortzeit und Kosten pro Gespräch gemessen.

## Ergebnis

Die Qualität war im Rahmen der Schwankung gleich, 57 und 56 Prozent gegenüber 58 und 51 Prozent. Bei der Antwortzeit lag Variante A deutlich vorn: knapp zwei Sekunden im Median gegenüber etwa 3,7 Sekunden, weil Variante B für jede Antwort ein bis zwei zusätzliche Runden zum Nachschlagen braucht. Die Kosten waren dank Prompt-Cache bei beiden ähnlich. Der Cache hält allerdings nur wenige Minuten, deshalb beginnt bei wenig Betrieb fast jedes Gespräch mit einem aufwendigeren ersten Aufruf.

Entschieden haben wir uns für Variante A ([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)), weil sie schneller ist und ohne Code zum Nachschlagen auskommt, den jemand pflegen müsste. Im {{< g "adr" >}}ADR{{< /g >}} steht auch, wann wir die Frage neu stellen: wenn die Wissensbasis über etwa 100.000 Tokens wächst.

An einer Stelle hinkt das Bild von der Küche: Ein Koch liest nicht das ganze Buch, bevor er ein Gericht kocht. Das Modell liest bei jeder Antwort alles mit, und das geht nur gut, weil der Prompt-Cache den immer gleichen Anfang wiederverwendet.

**Was ich daraus mitnehme:** Für eine kleine, stabile Wissensbasis ist Context Stuffing mit Prompt Caching einfacher und schneller als RAG oder Tool Calling. Ein Spike mit festem Zeitrahmen und eine Schwelle für die Neubewertung im ADR machen aus einer Bauchentscheidung eine messbare.
