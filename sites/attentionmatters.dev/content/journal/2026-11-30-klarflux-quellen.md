---
title: "Jede Quelle weiß etwas anderes über eine Stelle"
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche"]
---

In einer Woche sind zu den LinkedIn-Alerts vier weitere Arten von Quellen dazugekommen. Das
Überraschende war nicht der Aufwand pro Quelle, sondern wie unterschiedlich viel jede
über dieselbe Art Stelle verrät.

## Von fast nichts bis zum ganzen Text

**Job-Alerts** von LinkedIn oder der Bundesagentur für Arbeit liefern vier Dinge:
Titel, Arbeitgeber, Ort und Link. Keinen Text. Die Portale selbst lese ich nicht, ihre
Nutzungsbedingungen verbieten das.

**Jobboards der Bewerbermanagement-Systeme** Ashby, Greenhouse und Lever haben offizielle,
offene Schnittstellen. Dort kommt die ganze Anzeige, direkt vom Arbeitgeber.

**Karriereseiten** listen ihre Stellen oft in einer Sitemap. Viele Seiten tragen
strukturierte Daten nach schema.org, weil Googles Jobsuche nur die liest. Ein einziger
Parser deckt damit viele Arbeitgeber ab.

**Remote-Jobboards** wie Himalayas liefern Text, aber auch Stellen, die nur in den USA
oder in Asien offen sind. Die sortiert klarflux jetzt aus, bevor sie gespeichert
werden.

## Was das für die Bewertung heißt

Ein Modell, das nur „Senior Consultant, Berlin“ sieht, rät. Mit Anzeigentext kann es
urteilen. Deshalb gilt
([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0019-aggregators-and-origins.md)):
Portale verteilen nur Hinweise, die eigentliche Stelle gehört dem Arbeitgeber. Wo es
geht, soll klarflux den Text deshalb dort holen, beim Original.

Auch der Ort ist nicht gleich Ort. Mal steht „Remote“, mal „Berlin (Vor Ort)“, mal nur
ein Land oder fünf Städte. Was davon Präsenz bedeutet, beschäftigt klarflux bis heute.

## Was ich daraus mitnehme

Code gibt es einmal pro Quellentyp, nicht pro Quelle. Ein neuer Arbeitgeber ist eine
Zeile im Sheet. Aber wie gut klarflux urteilt, entscheidet am Ende die schwächste
Quelle, nicht die beste.
