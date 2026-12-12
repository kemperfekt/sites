---
title: "Ein Quality Gate, dem ich trauen kann"
date: 2026-12-09
draft: false
projects: ["klarflux"]
tags: ["klarflux", "evaluation", "quality-gate", "llm", "ci"]
---

klarflux hatte eine Evaluation, die rot wurde, ohne dass sich etwas geändert hatte. Ein
Signal, das ohne Grund rot ist, sagt aber nichts mehr aus. Seit dem 9. Dezember misst
die Evaluation deshalb gegen eine Baseline, also gegen das, was der unveränderte Stand
tatsächlich leistet, und ist damit ein Quality Gate, dem ich trauen kann.

## Kontext

Die KI-Schritte in klarflux, etwa die Einschätzung, ob eine Stelle zu meinem Profil
passt, werden mit einem synthetischen Testsatz geprüft: erfundene Anzeigen, für die das
richtige Ergebnis feststeht. Ändert sich ein Prompt, muss er diesen Testsatz bestehen.
Die Prüfung lief bisher einmal und verglich gegen feste 80 Prozent. Sprachmodelle
antworten aber nicht jedes Mal gleich, und so war die Prüfung auf dem unveränderten
Hauptstand an zwei Tagen rot, einmal wegen zweier fehlender Antworten und einmal, weil
eine Antwort des Modells abgeschnitten und damit unbrauchbar war. Weil ich den Code nicht selbst reviewe, sondern
mich auf solche Signale verlasse, war das ein echtes Problem: Eine wichtige Änderung, der
Schutz vor manipulierten Anzeigen, lag deshalb fest, bis die Prüfung wieder etwas
aussagt.

## Vorgehen

Zuerst haben wir gemessen, statt zu raten. Jeder der vier KI-Schritte lief auf dem
unveränderten Stand zehn- bis fünfzehnmal. Dabei zeigte sich, dass die Abweichungen
immer dieselben wenigen Grenzfälle betreffen, zum Beispiel eine passende Stelle, die
als „unsicher“ eingestuft wird. Ein teurer Fehler war in keinem Lauf dabei.

Darauf baut das neue Gate auf. Jeder Schritt läuft dreimal, und gewertet wird der
mittlere Lauf, der Median, gegen den schlechtesten Lauf, den wir auf dem
unveränderten Stand gemessen haben. Eine Änderung fällt also erst durch, wenn sie den
typischen Lauf unter das bisher schlechteste Ergebnis drückt. Fehlende Antworten werden
getrennt von falschen gezählt und einmal nachgefragt, so wie es auch der tägliche Lauf
am nächsten Tag tun würde. Und es gibt Fehler, die unabhängig von jeder Quote sofort
durchfallen: wenn eine passende Stelle verloren geht oder ein Ausschlussgrund erkannt
wird, den es nicht gibt. Diese Fehler würden mir eine gute Stelle verstecken, und das
darf keine Statistik ausgleichen.

## Ergebnis

Ein Programm ersetzt jetzt vier einzelne Evaluationsskripte, alle Schritte laufen auch
dann, wenn ein früherer scheitert, und die Zusammenfassung zeigt pro Schritt, welche
Fälle schwanken. Auf dem unveränderten Stand ist das Gate in jedem Lauf grün. Direkt
danach konnten wir damit die zurückgestellte Änderung prüfen, den Schutz vor
manipulierten Anzeigen, um den es im nächsten Beitrag geht. Für mich ist das ein
wichtiges Learning im Umgang mit Sprachmodellen: Ein einzelner Lauf gegen eine feste
Schwelle ist kein Test, solange man die normale Streuung nicht kennt.
