---
title: "Das Wissen zieht aus Excel aus"
description: "Wie die Wissensbasis von WuffChat aus Excel in versionierte Markdown-Dateien umgezogen ist, und welche Excel-Falle dabei auffiel."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
---

## Kontext

Das Wissen hinter WuffChat sollte nachvollziehbar werden, Zeile für Zeile. Aus V2 lag es in einer Excel-Datei, aus der ein Skript eine Vektordatenbank befüllt hat. Für V3 sollte es als Text im Repository liegen, versioniert und mit sichtbaren Änderungen. Wie bei jedem Umzug war das die Gelegenheit, jedes Stück einmal in die Hand zu nehmen. Außerdem fehlte zehn Verhaltensweisen die Erste Hilfe, also ein konkreter Rat, was der Mensch tun kann.

## Vorgehen

Wir haben ein kleines Skript geschrieben, das jedes Tabellenblatt in eine Markdown-Datei umwandelt: 20 Verhaltensweisen, 11 Übungen, 17 Rassegruppen mit 503 Rassen, die vier Instinkte und sechs allgemeine Themen, zusammen etwa 55.000 bis 65.000 Tokens.

Dabei fiel eine typische Excel-Falle auf, gewissermaßen eine falsch beschriftete Kiste: Gruppencodes wie „1.2“ hatte Excel als Datum gespeichert. Das Skript dreht das zurück und bricht ab, sobald noch ein Datum oder ein leeres Feld durchrutschen würde. Für die fehlenden Erste-Hilfe-Texte gab es Entwürfe, die nur Übungen aus derselben Wissensbasis verwenden. Ich habe sie einzeln geprüft, am 11. Dezember freigegeben und zwei davon nach meinem fachlichen Feedback umschreiben lassen, etwa beim Alleinbleiben: in kleinen Schritten üben, nie länger, als der Hund ruhig bleibt.

## Ergebnis

Seitdem sind die Markdown-Dateien die einzige Quelle des Wissens, und jede Änderung daran ist ein Pull Request mit Diff. Das Format hielt beide Wege des späteren Spikes offen: das ganze Wissen im Kontext oder einzelne Einträge zum Nachschlagen. Tippfehler in den Überschriften haben wir bewusst stehen lassen, weil der Inhalt von mir kommt und die Konvertierung ihn nicht verändern sollte.

An einer Stelle hinkt das Bild vom Umzug: Ein Umzug ist irgendwann vorbei. Hier hat er eine bleibende Folge, denn jede künftige Änderung am Wissen ist jetzt ein Pull Request mit Diff.

**Was ich daraus mitnehme:** Fachwissen für ein Sprachmodell gehört als Text unter Versionskontrolle (Knowledge as Code), dann ist jede Änderung ein reviewbarer Diff. Eine Konvertierung sollte bei unerwarteten Werten hart abbrechen (fail fast), statt still falsche Daten weiterzugeben.
