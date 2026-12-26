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

Der sicherste Schlüssel ist der, den es nicht gibt. klarflux soll Job-Alerts aus einem Ordner in Google Drive lesen und die Ergebnisse in ein Google Sheet schreiben, und zwar täglich in GitHub Actions. Normalerweise legt man dafür einen Schlüssel für ein Dienstkonto als Secret in GitHub ab, und genau das wollte ich vermeiden. Ein solcher Schlüssel ist wie ein Haustürschlüssel, den man beim Nachbarn hinterlegt: Er funktioniert für jeden, der ihn in die Hand bekommt, und das so lange, bis jemand das Schloss tauscht.

## Vorgehen

Wir haben stattdessen Workload Identity Federation eingerichtet, ein Verfahren, das ich zugegebenermaßen vorher nicht kannte. Jeder Workflow-Lauf bekommt von GitHub ein kurzlebiges, signiertes Token, gewissermaßen einen Ausweis mit dem Vermerk: Ich bin ein Lauf aus dem Repository attentionmatters-dev/klarflux. Google prüft die Signatur und zusätzlich eine Bedingung, die ich festgelegt habe, nämlich dass nur Läufe aus genau diesem Repository hineindürfen. Erst dann gibt Google ein Zugriffstoken für das Dienstkonto heraus, das nach einer Stunde verfällt. Im Workflow braucht es dafür die Berechtigung `id-token: write` und einen Anmeldeschritt, aber kein Geheimnis, und das Dienstkonto sieht nur, was ich mit ihm teile.

Eingerichtet habe ich das vom Smartphone aus, und ein paar Dinge haben dabei gehakt. Drive schlägt Dienstkonten beim Teilen nicht vor, die Adresse muss man komplett eintippen. Die Ordner-ID muss genau aus der URL geschnitten werden, sonst gibt es einen 404. Und die erste Version unserer Zugriffsprüfung meldete Erfolg, obwohl Drive die Anfrage abgelehnt hatte.

## Ergebnis

Es gibt keinen Schlüssel, der irgendwo liegt und gestohlen werden könnte, und damit auch keinen, den ich schützen oder erneuern muss. Die Stolpersteine stehen jetzt in der [Anleitung](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/operations/setup-google.md), und die Zugriffsprüfung scheitert inzwischen, wenn sie scheitern soll.

Ausweis und Zugriffstoken verfallen nach kurzer Zeit. Wer eines davon abfängt, hat deshalb nur ein kleines Zeitfenster.

**Was ich daraus mitnehme:** Workload Identity Federation mit {{< g "oidc" >}}OIDC{{< /g >}}-Tokens aus GitHub Actions ersetzt langlebige Service-Account-Keys und schränkt den Zugriff per Bedingung auf ein einzelnes Repository ein. Ein Test, der nicht scheitern kann, ist kein Test: Auch Prüfskripte brauchen einen Negativfall.
