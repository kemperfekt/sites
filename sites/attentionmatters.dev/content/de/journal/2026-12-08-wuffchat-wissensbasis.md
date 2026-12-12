---
title: "Das Wissen zieht aus Excel aus"
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
---

## Kontext

Das Wissen hinter WuffChat lag aus V2 in einer Excel-Datei, aus der ein Skript eine
Vektordatenbank befüllt hat. Für V3 sollte das Wissen im Repository liegen, als Text,
den man versionieren und dessen Änderungen man nachvollziehen kann. Außerdem hatten
zehn Verhaltensweisen in der Datei keine Erste Hilfe, also keinen konkreten Rat, was
der Mensch tun kann.

## Vorgehen

Ein kleines Skript wandelt jedes Tabellenblatt in eine Markdown-Datei um: 20
Verhaltensweisen, 11 Übungen, 17 Rassegruppen mit 503 Rassen, die vier Instinkte und
sechs allgemeine Themen, zusammen etwa 55.000 bis 65.000 Tokens. Dabei ist eine
typische Excel-Falle aufgefallen: Gruppencodes wie „1.2“ hatte Excel als Datum
gespeichert. Das Skript dreht das zurück und bricht ab, wenn noch ein Datum oder ein
leeres Feld durchrutschen würde. Für die zehn fehlenden Erste-Hilfe-Texte gab es
Entwürfe, die nur Übungen aus derselben Wissensbasis verwenden. Ich habe sie einzeln
geprüft, am 11. Dezember freigegeben und zwei davon nach meinem fachlichen Feedback
umschreiben lassen, zum Beispiel beim Alleinbleiben: in kleinen Schritten üben, nie
länger, als der Hund ruhig bleibt.

## Ergebnis

Seitdem sind die Markdown-Dateien die Quelle des Wissens, und jede Änderung daran ist
ein Pull Request mit Diff. Das Format hat beide Optionen des späteren Spikes offen
gehalten, also das ganze Wissen im Kontext oder einzelne Einträge zum Nachschlagen.
Tippfehler in den Überschriften haben wir bewusst nicht korrigiert, weil der Inhalt
von mir kommt und nicht von der Konvertierung verändert werden sollte.
