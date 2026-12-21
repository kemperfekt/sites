---
title: "Ein Qualitätsstandard für alle Projekte"
description: "Wie ADR-0016 Qualitätsziele, Supply Chain Security und Grenzen gegen Code-Erosion als gemeinsame Basis in alle Repositories brachte."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
---

## Kontext

Ein Agent kann kein Ziel treffen, das nirgends steht. Bei fruehlux, WuffChat und klarflux setze ich Ziel und Rahmen, Claude schreibt den Code, und die CI ist die verbindliche Kontrolle. Das trägt aber nur so weit wie der Rahmen. Beim Bauen gibt es dafür die Bauordnung: Sie schreibt nicht vor, wie ein Haus aussieht, aber was es tragen muss und wie das geprüft wird. Ein Review der drei Repositories Anfang Dezember zeigte einen recht ausgereiften Prozess mit vier Lücken: Qualitätsziele wie Performance standen nirgends, Abhängigkeiten wurden nicht überall auf Schwachstellen geprüft und fremde GitHub Actions hingen an umbiegbaren Versionsbezeichnungen, Warnsignale für wuchernden Code waren nur Anweisung statt Prüfung, und Regeln für kleine, günstige Agenten-Sessions galten nur in klarflux.

## Vorgehen

In ADR-0016 haben wir drei Wege verglichen: Jedes Projekt schließt seine Lücken selbst, ein Template-Repository als Software Factory oder eine gemeinsame Basis in fruehlux. Ein Template wäre sauberer gewesen, aber dafür ändern sich die Konventionen noch zu oft, also wurde es die gemeinsame Basis.

Jedes Projekt schreibt drei bis fünf priorisierte Qualitätsziele, jedes mit Szenario, Messgröße, Schwellenwert und Prüfstelle. Ein Ziel ohne automatische Prüfung gilt ausdrücklich als Lücke. Die Ziele unterscheiden sich bewusst: bei der Plattform Sicherheit, Reproduzierbarkeit und Kosten, bei WuffChat Antwortqualität und Robustheit, bei klarflux, dass nichts Relevantes verloren geht. Für die Lieferkette prüft Trivy die Abhängigkeiten, fremde Actions sind auf den Commit-Hash festgelegt, und Dependabot hält sie aktuell. Die CI meldet Dateien über 300 Zeilen, Sessions bleiben klein mit einer Übergabe im Issue, und Evaluationen laufen bei Prompt-Änderungen nur als Smoke-Set.

Die Lieferkette kam sofort als eigene Story in jedes Projekt, weil sie ein Sicherheitsrisiko war. Alles andere kommt mit, sobald eine Story die betroffenen Dateien ohnehin anfasst.

## Ergebnis

WuffChat hat die Basis am selben Tag übernommen, klarflux am nächsten, und halokline hatte sie von Anfang an. Ich messe Ergebnisse jetzt an aufgeschriebenen Zielen statt an meinem Eindruck, und die Agenten bekommen ihr Feedback von Prüfungen statt von einem Code-Review. Der Preis steht im {{< g "adr" >}}ADR{{< /g >}}: mehr Dokumente zu pflegen, schwerer lesbare Pipelines und mehr Update-Pull-Requests, die wir wöchentlich bündeln.

An einer Stelle hinkt das Bild von der Bauordnung: Dort prüft ein Amt, und das meist einmal. Bei uns prüft die CI bei jeder Änderung, und ein Ziel ohne automatische Prüfung gilt als Lücke.

**Was ich daraus mitnehme:** Qualitätsziele als Quality Attribute Scenarios mit Messgröße und Schwellenwert machen Qualität für KI-Agenten überprüfbar. Pinning auf Commit-Hashes und Dependency Scanning sind Pflicht, sobald Agenten bei grüner CI selbst mergen.
