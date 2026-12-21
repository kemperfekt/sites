---
title: "Messen, was klarflux nicht zeigt"
description: "Wie klarflux seine KI-Schritte in zwei Schichten evaluiert: Offline-Evaluation als Quality Gate, Feld-Evaluation alle 14 Tage gegen echte Entscheidungen und eine Recall-Probe, die jeder verpassten Stelle eine Ursache zuordnet."
date: 2026-12-16
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "recall", "llm", "quality-gate"]
---

## Kontext

Ein Netz zeigt nur die Fische, die es fängt. Bei klarflux ist es genauso: Eine Stelle, die aussortiert wird, sehe ich nie und kann sie deshalb auch nicht vermissen. KI entscheidet in klarflux an sieben Stellen mit, im {{< g "adr" >}}ADR{{< /g >}} Touchpoints genannt, von der Suche hinter den LinkedIn-Alerts über die Rollenpassung bis zu den Bewerbungsunterlagen. Geprüft wurden sie bisher auf zwei Wegen. Die Offline-Evaluation auf synthetischen Testsätzen läuft vor jedem Merge als {{< g "quality-gate" >}}Quality Gate{{< /g >}} und schützt vor Regressionen, sagt aber nichts über echte Anzeigen. Einzelanalysen beantworten eine konkrete Sorge, jede mit eigenen Maßen, und danach schaut niemand mehr hin.

## Vorgehen

Am 14. Dezember haben wir die {{< g "evaluation" >}}Evaluation{{< /g >}} deshalb in einem ADR neu angelegt, als Referenz für alle KI-Schritte des Projekts. Die Offline-Evaluation bleibt das Gate. Dazu kommt eine Feld-Evaluation auf echten Daten, die alle 14 Tage läuft und nur ein Signal gibt, also nie einen Merge oder Lauf blockiert. Als Ground Truth dienen meine eigenen Entscheidungen: Relevant ist eine Stelle, die ich behalte oder auf die ich mich bewerben will. Jeder Touchpoint bekommt einen festen Satz an Messgrößen, und eine Quote aus weniger als 20 bewerteten Stellen erscheint als „zu wenige“ statt als Zahl, damit niemand aus Rauschen Schlüsse zieht.

Bleibt das Netz vom Anfang. Dafür gibt es die {{< g "precision-und-recall" >}}Recall{{< /g >}}-Probe, die wir am 16. Dezember als ersten Teil umgesetzt haben. Alle 14 Tage sucht eine Claude-Session an festen Orten, die ich freigegeben habe, nach offenen Stellen, die passen würden, und legt sie in einem Eingangskorb ab. Den Rest erledigt Code: Er gleicht jede Stelle mit dem Bestand ab und ordnet sie genau einer Ursache zu, etwa aussortiert von der Titelregel, der Rollenpassung, einem Must-have oder dem Ort, oder von der Quelle nie geliefert. Das Finden ist Urteil, das Zählen ist Verfahren, und so bleiben die Ursachen nachvollziehbar.

Die Ergebnisse landen in einer eigenen Tabelle, eine Zeile pro Messgröße mit Zeitraum, Touchpoint und Stichprobengröße. Die Namen sind so gewählt, dass sie später unverändert als OpenMetrics-Werte in ein Monitoring mit Prometheus und Grafana passen.

Der erste echte Lauf scheiterte zugegebenermaßen am Lese-Kontingent der Google Sheets API, weil der neue Schritt zwölf Tabellenblätter las, obwohl der Eingangskorb leer war. Seitdem liest er nur, wenn es etwas zu prüfen gibt, und wiederholt Lesezugriffe mit Backoff. Schreibzugriffe wiederholt er bewusst nicht, damit keine Zeile doppelt entsteht.

## Ergebnis

Statt einer Analyse pro Sorge hat klarflux jetzt einen Takt, feste Messgrößen und eine Ursache für jede verpasste Stelle. Ob eine Änderung an den Alerts geschadet hat, soll künftig die letzte Evaluation beantworten. Die Messgrößen der übrigen Touchpoints und Challenger, etwa ein zweites Modell im Schattenbetrieb, folgen als eigene Stories.

An einer Stelle hinkt das Bild vom Netz: Ein Fischer kann nicht nachzählen, was durch die Maschen geht. Die Recall-Probe tut genau das, wenn auch nur als Stichprobe an festen Orten.

**Was ich daraus mitnehme:** Precision lässt sich an den eigenen Entscheidungen messen, Recall nur mit einer Stichprobe von außen. Eine belastbare Evaluation von LLM-Systemen braucht deshalb beides: eine Offline-Evaluation als Quality Gate gegen Regressionen und eine Feld-Evaluation mit Ground Truth aus echten Entscheidungen, festen Metriken, einer Mindest-Stichprobe und einer Taxonomie der Fehlerursachen für jeden Miss.
