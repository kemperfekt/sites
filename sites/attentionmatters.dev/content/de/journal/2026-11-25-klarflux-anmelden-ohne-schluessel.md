---
title: "Ein Ausweis statt eines Schlüssels"
description: "Wie Workload Identity Federation GitHub Actions bei Google Cloud anmeldet, ganz ohne Service-Account-Key als Secret."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
---

## Kontext

Der sicherste Schlüssel ist der, den es nicht gibt. klarflux liest Job-Alerts aus einem Ordner in Google Drive und schreibt die Ergebnisse in ein Google Sheet, der tägliche Lauf passiert aber in GitHub Actions. Normalerweise legt man dafür einen Schlüssel für ein Dienstkonto als Secret in GitHub ab, und genau das wollte ich vermeiden. Ein solcher Schlüssel ist wie ein Generalschlüssel, der unter der Fußmatte liegt: Er funktioniert für jeden, der ihn findet, und das so lange, bis jemand das Schloss tauscht.

## Vorgehen

Wir haben stattdessen Workload Identity Federation eingerichtet, ein Verfahren, das ich zugegebenermaßen vorher nicht kannte. Jeder Workflow-Lauf bekommt von GitHub ein kurzlebiges, signiertes Token, gewissermaßen einen Ausweis mit dem Vermerk: Ich bin ein Lauf aus dem Repository kemperfekt/klarflux. Google prüft die Signatur und zusätzlich eine Bedingung, die ich festgelegt habe, nämlich dass nur Läufe aus genau diesem Repository hineindürfen. Erst dann gibt Google ein Zugriffstoken für das Dienstkonto heraus, das nach einer Stunde verfällt. Im Workflow steht dafür nur die Zeile `id-token: write`, und das Dienstkonto sieht nur den einen Ordner und das Sheet, die ich mit ihm geteilt habe.

Eingerichtet habe ich das vom Smartphone aus, und ein paar Dinge haben dabei gehakt. Drive schlägt Dienstkonten beim Teilen nicht vor, die Adresse muss man komplett eintippen. Die Ordner-ID muss genau aus der URL geschnitten werden, sonst gibt es einen 404. Und die erste Version unserer Zugriffsprüfung meldete Erfolg, obwohl Drive die Anfrage abgelehnt hatte.

## Ergebnis

Es gibt keinen Schlüssel, der irgendwo liegt und gestohlen werden könnte, und damit auch keinen, den ich schützen oder erneuern muss. Die Stolpersteine stehen jetzt in der [Anleitung](https://github.com/kemperfekt/klarflux/blob/main/docs/setup-google.md), und die Zugriffsprüfung scheitert inzwischen, wenn sie scheitern soll.

An einer Stelle hinkt das Bild vom Ausweis: Ein echter Ausweis gilt jahrelang, dieser nur für einen einzigen Lauf. Genau darin liegt seine Stärke, denn wer ihn abfängt, kann wenig damit anfangen.

**Was ich daraus mitnehme:** Workload Identity Federation mit {{< g "oidc" >}}OIDC{{< /g >}}-Tokens aus GitHub Actions ersetzt langlebige Service-Account-Keys und schränkt den Zugriff per Bedingung auf ein einzelnes Repository ein. Ein Test, der nicht scheitern kann, ist kein Test: Auch Prüfskripte brauchen einen Negativfall.
