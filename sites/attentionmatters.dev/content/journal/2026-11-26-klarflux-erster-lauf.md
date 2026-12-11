---
title: "Jeden Morgen ein Lauf, ohne Zugriff auf mein Postfach"
date: 2026-11-26
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "mvp"]
---

Seit heute läuft klarflux jeden Morgen von selbst. Es liest neue Stellen aus den
Job-Alerts von LinkedIn, speichert nur die, die es noch nicht kennt, und schreibt
das Ergebnis in mein Google Sheet. Jeder Lauf hinterlässt eine Zeile im Protokoll.

## Das Postfach bleibt bei Google

Die Alerts liegen in Gmail. Der naheliegende Weg wäre gewesen, dem Lauf Zugriff auf
das Postfach zu geben. Das wollte ich nicht. Stattdessen kopiert ein kleines Apps
Script nur die Alert-Mails in einen Ordner in Google Drive und löscht sie dort nach
drei Tagen wieder. Der Lauf sieht nur diesen Ordner und das Sheet, nie das Postfach
([ADR-0017](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0017-access-to-job-alerts-and-google-storage.md)).

## Kein gespeicherter Schlüssel

GitHub Actions meldet sich über Workload Identity Federation bei Google an. Es gibt
keinen Schlüssel für das Dienstkonto, der irgendwo liegen und verloren gehen könnte.
Das Einrichten hat länger gedauert als gedacht, die Stolpersteine stehen jetzt in der
[Anleitung](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md).

## Erst einfache Regeln

Neue Stellen laufen durch ein paar Schlüsselwort-Regeln, etwa gegen Praktika oder
Werkstudentenstellen. Aussortierte Stellen werden nie gelöscht, sie bleiben mit Regel
und Grund im Sheet. Im Zweifel kommt eine Stelle durch: Eine verpasste gute Stelle
kostet mehr als eine unpassende, die ich selbst wegklicke.

## Was ich daraus mitnehme

Die Logik bleibt in Python mit Tests, das Apps Script kopiert nur. So steckt nichts
Wichtiges in einem Skript, das ich nur im Browser-Editor ändern kann. Und die
sicherste Berechtigung ist die, die der Lauf gar nicht erst bekommt.
