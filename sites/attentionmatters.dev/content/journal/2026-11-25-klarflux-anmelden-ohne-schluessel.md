---
title: "Anmelden ohne Schlüssel: GitHub zeigt Google seinen Ausweis"
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit"]
---

klarflux liest die Job-Alerts aus einem Ordner in Google Drive und schreibt die
Ergebnisse in ein Google Sheet. Der tägliche Lauf passiert aber in GitHub Actions, und
der muss sich dafür irgendwie bei Google anmelden. Normalerweise legt man dazu einen
Schlüssel für ein Dienstkonto als Secret in GitHub ab. Das wollte ich eigentlich
vermeiden, und es geht tatsächlich auch ohne.

## GitHub zeigt Google seinen Ausweis

Das Verfahren heißt Workload Identity Federation, und ehrlich gesagt kannte ich das so
noch nicht. Jeder Workflow-Lauf bekommt von GitHub ein kurzlebiges, signiertes Token,
also so etwas wie einen Ausweis, auf dem steht: Ich bin ein Lauf aus dem Repository
kemperfekt/klarflux. Google prüft die Signatur und zusätzlich eine Bedingung, die ich
festgelegt habe, nämlich dass nur Läufe aus genau diesem Repository reindürfen. Erst
dann gibt Google ein Zugriffstoken für das Dienstkonto heraus, und das verfällt nach
einer Stunde wieder.

Das heißt, es gibt keinen Schlüssel, der irgendwo herumliegt und gestohlen werden
könnte. Im Workflow steht dafür nur die Zeile `id-token: write`. Dazu kommt, dass das
Dienstkonto nur den einen Ordner und das Sheet sieht, die ich mit ihm geteilt habe,
und nicht mein Postfach.

## Was beim Einrichten gehakt hat

Eingerichtet habe ich das Ganze vom Smartphone aus, über die Konsolen von Google Cloud,
Drive und Apps Script. Ein paar Dinge haben dabei gehakt: Drive schlägt Dienstkonten
beim Teilen nicht vor, die Adresse muss man komplett eintippen. Die Ordner-ID muss
genau aus der URL herausgeschnitten werden, sonst gibt es einen 404. Und die erste
Version der Zugriffsprüfung hat Erfolg gemeldet, obwohl Drive die Anfrage abgelehnt
hatte. Diese Stolpersteine haben wir in die
[Anleitung](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md)
aufgenommen.

## Was ich daraus mitnehme

Am meisten hat mich überzeugt, dass es den Schlüssel einfach nicht gibt und ich mich
deshalb auch nicht darum kümmern muss, ihn zu schützen oder zu erneuern. Und die
fehlerhafte Zugriffsprüfung hat mich daran erinnert, dass ein Test nur etwas taugt,
wenn er auch scheitern kann.
