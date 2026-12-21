---
title: "Welche Kennzahlen gehören auf eine Projektseite?"
description: "Wie wir öffentliche und interne Kennzahlen getrennt haben: Outcome-KPIs wie Verfügbarkeit, Lead Time for Changes mit DORA-Stufe und Antwortqualität auf der Website, alles Übrige bleibt im internen Monitoring."
date: 2026-12-21
publishDate: 2026-12-24T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["kpi", "outcome", "dora", "lead-time", "verfuegbarkeit", "monitoring", "evaluation"]
---

## Kontext

Seit das Monitoring läuft, gibt es zu jedem Projekt Dutzende Messwerte: Speicher, Antwortzeiten, Deployments, Fehlerraten, Kosten. Die Frage war, welche davon auf die Projektseiten gehören. Zeigt man alle, liest niemand mehr etwas heraus, und zeigt man die falschen, beschreiben sie Technik statt Wirkung.

Das Auto löst dasselbe Problem seit Jahrzehnten. Auf dem Armaturenbrett stehen Tempo, Tankfüllung und eine Warnleuchte, mehr braucht man zum Fahren nicht. Die Hunderte Werte aus dem Steuergerät liest die Werkstatt mit ihrem Diagnosegerät aus.

## Vorgehen

Für jedes Projekt habe ich entschieden, was aufs Armaturenbrett kommt. Die Regel dafür: wenige Outcome-KPIs, also Zahlen, die zeigen, was beim Nutzer ankommt, jeweils mit Ziel oder Vergleichswert.

Bei fruehlux sind das die Verfügbarkeit über 30 Tage und die Lead Time for Changes, also die Zeit von einer Änderung im Code, bis sie live ist. Diese Zahl ordnen wir nach den Stufen des DORA-Reports ein, einer jährlichen Studie zur Leistung von Softwareteams. Bei WuffChat ist es die Antwortqualität aus der wöchentlichen {{< g "evaluation" >}}Evaluation{{< /g >}}, dazu drei Prüfungen: Balu bleibt in seiner Rolle, gibt keine riskanten Ratschläge, und der KI-Hinweis ist sichtbar. Deployment-Häufigkeit, Fehlerrate, Wiederherstellungszeit, Auslastung und Kosten bleiben in der Werkstatt, also im internen Monitoring.

Wichtig war uns auch, wie die Zahlen auf die Website kommen. Ein Workflow liest einmal am Tag eine feste Liste von Werten aus dem Monitoring und legt sie per Pull Request als Datei in das Repository der Website. Die Seite ist danach statisch, es gibt kein Skript und keine Verbindung von der Website ins Monitoring. Wer die Seite besucht, sieht also Zahlen und keine Schnittstelle.

## Ergebnis

Jede Projektseite hat jetzt die Tabs *Leistung* und *Architektur*. Unter *Leistung* stehen Status, Kennzahlen und Qualitätsziele, unter *Architektur* die Bausteine, die wichtigsten Entscheidungen und Sicherheitsmaßnahmen, jeweils verlinkt auf ihre {{< g "adr" >}}ADRs{{< /g >}}. Für fruehlux ergab der erste Lauf gegen die echte Historie 27 Deployments in 30 Tagen, im Schnitt rund 79 Minuten von der Änderung bis live: nach DORA die Stufe Elite.

An einer Stelle hinkt das Bild vom Armaturenbrett: Der Tacho zeigt den Moment, unsere Zahlen kommen einmal am Tag. Für eine Projektseite reicht das, denn wer sie liest, will den Trend sehen und nicht die letzte Sekunde.

Was ich daraus mitnehme: Öffentliche Kennzahlen sind Outcome-KPIs mit Ziel und Benchmark, etwa DORA-Stufen, und nicht alles, was das Monitoring hergibt. Ein täglicher statischer Export mit einer Allowlist von Werten zeigt sie, ohne das Monitoring von außen erreichbar zu machen.
