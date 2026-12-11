---
title: "Anmelden ohne Schlüssel: GitHub zeigt Google seinen Ausweis"
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit"]
---

klarflux liest Job-Alerts aus Google Drive und schreibt Ergebnisse in ein Google Sheet.
Der Lauf dafür steckt in GitHub Actions. Er muss sich also bei Google anmelden. Der
übliche Weg: ein Schlüssel für ein Dienstkonto, als Secret in GitHub. Den gibt es bei
klarflux nicht.

## Ein Ausweis statt eines Passworts

Workload Identity Federation kannte ich vorher nicht. Jeder Workflow-Lauf bekommt von
GitHub ein kurzlebiges, signiertes Token, eine Art Ausweis: „Ich bin ein Lauf im
Repository kemperfekt/klarflux.“ Google prüft die Signatur und eine Bedingung, die
ich festgelegt habe: Nur Läufe aus genau diesem Repository dürfen rein. Dann gibt
Google ein Zugriffstoken für das Dienstkonto heraus, das nach einer Stunde verfällt.

Es gibt also nichts, das irgendwo liegt und gestohlen werden kann. Im Workflow steht
nur eine Zeile `id-token: write`. Und das Dienstkonto sieht nur einen Ordner und ein
Sheet, die ich mit ihm geteilt habe, nie mein Postfach.

## Was beim Einrichten hakte

Alles lief über die Konsolen von Google Cloud, Drive und Apps Script, vom Smartphone
aus. Drive schlägt Dienstkonten beim Teilen nicht vor, man muss die Adresse ganz
eintippen. Die Ordner-ID muss genau aus der URL geschnitten werden, sonst gibt es
einen 404. Und die erste Version der Zugriffsprüfung meldete Erfolg, obwohl Drive die
Anfrage abgelehnt hatte. Die Stolpersteine stehen jetzt in der
[Anleitung](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md).

## Was ich daraus mitnehme

Der beste Schlüssel ist der, den es nicht gibt. Und eine Prüfung, die nicht scheitern
kann, prüft nichts.
