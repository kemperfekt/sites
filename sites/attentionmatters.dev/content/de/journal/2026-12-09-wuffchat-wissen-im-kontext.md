---
title: "Muss eine KI ihr Wissen nachschlagen?"
description: "Braucht ein Chatbot RAG, oder passt sein Wissen in den Kontext? Ein Spike mit WuffChat zeigt gleiche Qualität bei halber Antwortzeit, und wo die Grenze liegt."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "openai", "rag", "spike", "adr", "prompt-caching"]
---

## Kontext

Ein Chatbot, der sich in einem Fachgebiet auskennen soll, braucht Zugang zu diesem Wissen. Dafür gibt es zwei Wege, wie in einer Küche: Entweder liegt das ganze Kochbuch aufgeschlagen neben dem Herd, oder für jedes Gericht geht jemand ins Archiv und holt das passende Rezept. Der zweite Weg ähnelt dem, was bei KI-Anwendungen als Retrieval-Augmented Generation bekannt ist, kurz RAG. Er lohnt sich, wenn das Archiv groß ist. Die Wissensbasis von WuffChat hat aber nur 58 Einträge, also war offen, ob wir dafür überhaupt ein Archiv brauchen.

## Vorgehen

Um das zu klären, haben wir beide Wege gebaut und verglichen, in einem {{< g "spike" >}}Spike{{< /g >}}, also einem kurzen Experiment für genau eine Frage. Im ersten Weg liest das Modell bei jeder Antwort die ganze Wissensbasis mit, das sind etwa 52.000 Tokens. Im zweiten sieht es nur ein Verzeichnis und holt sich die passenden Einträge über Werkzeuge. Beide liefen zweimal durch dieselben 15 Szenarien, und wir haben Qualität, Antwortzeit und Kosten gemessen.

## Ergebnis

Mit dem offenen Kochbuch ging es schneller, und das Ergebnis war genauso gut. Eine Antwort dauerte im Median knapp zwei Sekunden, mit Nachschlagen waren es 3,5 bis 3,7 Sekunden, weil jeder Gang ins Archiv eine zusätzliche Runde mit dem Modell bedeutet.

Bei der Qualität lagen beide im Rahmen der üblichen Schwankung gleichauf: 57 und 56 Prozent der Kriterien waren mit dem ganzen Wissen erfüllt, 58 und 51 Prozent mit Nachschlagen. Auch die Kosten waren ähnlich. Gut sind solche Werte noch nicht. Das lag aber vor allem an den vorläufigen Anweisungen und nicht daran, wie das Modell an sein Wissen kommt.

Entschieden habe ich mich deshalb für den einfacheren Weg, der auch ohne zusätzlichen Code zum Nachschlagen auskommt. Er hat zwei Grenzen, die wir in [ADR-009](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md) festgehalten haben. Wirtschaftlich bleibt er nur, solange der Anbieter den immer gleichen Anfang der Anfrage zwischenspeichert (Prompt Caching). Und wächst die Wissensbasis über etwa 100.000 Tokens, stellen wir die Frage neu.

**Was ich daraus mitnehme:** Für eine kleine, stabile Wissensbasis ist der volle Kontext mit Prompt Caching einfacher und schneller als das Nachschlagen per Tool Calling. Ein Spike mit gleichen Testfällen für beide Varianten macht die Entscheidung messbar, und eine Schwelle im {{< g "adr" >}}ADR{{< /g >}} sagt, wann sie wieder auf den Tisch gehört.
