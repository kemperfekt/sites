---
title: "Quality Gate"
description: "Was ist ein Quality Gate? Eine automatische Prüfung, die eine Änderung nur durchlässt, wenn sie festgelegte Schwellen erfüllt."
match: ["Quality Gate", "Quality Gates"]
---

Ein Quality Gate ist eine Prüfung in der Pipeline, an der eine Änderung vorbei muss, bevor sie in den Hauptzweig darf. Es prüft messbare Schwellen: Tests grün, kein bekanntes Sicherheitsproblem, {{< g "evaluation" >}}Evaluation{{< /g >}} über dem Zielwert.

Am Flughafen ist das die Sicherheitskontrolle. Niemand verhandelt dort, ob die Flasche Wasser diesmal mit darf. Die Regel steht vorher fest, und sie gilt für alle gleich.

Der Wert eines Quality Gates liegt darin, dass es nicht müde wird und keine Ausnahmen aus Zeitdruck macht. Wenn Agenten Code schreiben, wird es zur wichtigsten Kontrolle, weil niemand jede Zeile liest.

An einer Stelle hinkt das Bild: Eine Sicherheitskontrolle findet nur, wonach sie sucht, und genauso ist es beim Quality Gate. Ein Ziel, das keine Prüfung hat, gilt bei mir deshalb ausdrücklich als offen.
