---
title: "Dreimal wiegen statt einmal"
description: "Wie ein Quality Gate für LLM-Evaluationen mit Baseline und Median aufhört, ohne Grund rot zu werden."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
---

## Kontext

klarflux hatte eine {{< g "evaluation" >}}Evaluation{{< /g >}}, die rot wurde, obwohl sich am Code nichts geändert hatte, und ein Signal, das ohne Grund rot ist, sagt nichts mehr aus. Es war wie eine Personenwaage, die bei jedem Wiegen etwas anderes zeigt: Wer einmal wiegt und gegen eine feste Grenze vergleicht, erschrickt mitunter ohne Grund.

Die KI-Schritte in klarflux, etwa die Einschätzung, ob eine Stelle zu meinem Profil passt, werden mit einem synthetischen Testsatz geprüft: erfundene Anzeigen, für die das richtige Ergebnis feststeht. Bisher lief diese Prüfung einmal und verglich gegen feste 80 Prozent. Sprachmodelle antworten aber nicht jedes Mal gleich, und so war die Prüfung auf dem unveränderten Hauptstand an zwei Tagen rot, einmal wegen zweier fehlender Antworten und einmal wegen einer abgeschnittenen Antwort.

Das war ein echtes Problem, weil ich den Code nicht selbst reviewe, sondern mich auf solche Signale verlasse. Eine wichtige Änderung, der Schutz vor manipulierten Anzeigen, lag deshalb fest.

## Vorgehen

Zuerst haben wir gemessen, statt zu vermuten. Jeder der vier KI-Schritte lief auf dem unveränderten Stand zehn- bis fünfzehnmal. Die Abweichungen betrafen immer dieselben wenigen Grenzfälle, zum Beispiel eine passende Stelle, die als „unsicher“ eingestuft wurde, und ein teurer Fehler war in keinem Lauf dabei.

Darauf baut das neue Gate auf, und zwar wie beim Wiegen: mehrmals messen und den mittleren Wert nehmen. Jeder Schritt läuft dreimal, und der mittlere Lauf, der Median, wird gegen den schlechtesten Lauf auf dem unveränderten Stand gewertet. Eine Änderung fällt also erst durch, wenn sie den typischen Lauf unter das bisher schlechteste Ergebnis drückt. Fehlende Antworten zählen wir getrennt von falschen und fragen sie einmal nach.

Einige Fehler fallen dagegen sofort durch, egal wie die Quote aussieht: wenn eine passende Stelle verloren geht oder ein Ausschlussgrund erkannt wird, den es nicht gibt. Solche Fehler würden mir eine gute Stelle verstecken, und das darf keine Statistik ausgleichen.

## Ergebnis

Auf dem unveränderten Stand ist das Gate jetzt in jedem Lauf grün, und die Zusammenfassung zeigt pro Schritt, welche Fälle schwanken. Direkt danach konnten wir damit die zurückgestellte Änderung prüfen, den Schutz vor manipulierten Anzeigen.

An einer Stelle hinkt das Bild von der Waage: Eine Waage schwankt zufällig in beide Richtungen. Ein Sprachmodell schwankt vor allem bei bestimmten Grenzfällen, und deshalb bekommt jeder Schritt seine eigene Baseline.

**Was ich daraus mitnehme:** LLM-Ausgaben sind nicht deterministisch, deshalb ist ein einzelner Lauf gegen eine feste Schwelle kein verlässlicher Test. Ein belastbares {{< g "quality-gate" >}}Quality Gate{{< /g >}} braucht eine gemessene Baseline der normalen Streuung, den Median über mehrere Läufe und harte Fehlerklassen, die unabhängig von jeder Quote durchfallen. So wird aus einem Flaky Test wieder ein Signal, auf das man Merge-Entscheidungen stützen kann.
