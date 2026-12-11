---
title: "Jede Quelle weiß etwas anderes über eine Stelle"
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche"]
---

Innerhalb einer Woche sind zu den LinkedIn-Alerts vier weitere Arten von Quellen
dazugekommen. Was mich dabei überrascht hat, war nicht so sehr der Aufwand pro Quelle,
sondern wie unterschiedlich viel die Quellen über eine Stelle verraten.

## Von fast nichts bis zur ganzen Anzeige

Die **Job-Alerts** von LinkedIn oder der Bundesagentur für Arbeit liefern eigentlich
nur vier Dinge: Titel, Arbeitgeber, Ort und einen Link, aber keinen Anzeigentext. Die
Portale selbst liest klarflux nicht, weil die Nutzungsbedingungen das verbieten.

Die **Jobboards der Bewerbermanagement-Systeme** Ashby, Greenhouse und Lever haben
offizielle, offene Schnittstellen, und dort bekommt man die komplette Anzeige direkt
vom Arbeitgeber.

Viele **Karriereseiten** listen ihre Stellen in einer Sitemap, und oft stehen auf den
Seiten strukturierte Daten nach schema.org, weil Googles Jobsuche genau die ausliest.
Damit deckt ein einziger Parser sehr viele Arbeitgeber ab.

**Remote-Jobboards** wie Himalayas liefern zwar Text, aber auch Stellen, die nur in den
USA oder in Asien offen sind. Die sortiert klarflux inzwischen aus, bevor sie überhaupt
gespeichert werden.

## Was das für die Bewertung bedeutet

Ein Modell, das nur „Senior Consultant, Berlin“ sieht, kann eigentlich nur raten. Mit
dem Anzeigentext kann es dagegen wirklich urteilen. Deshalb haben wir festgehalten
([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0019-aggregators-and-origins.md)),
dass Portale nur Hinweise auf Stellen verteilen und die eigentliche Stelle dem
Arbeitgeber gehört. Wo es möglich ist, soll klarflux den Text deshalb beim Original
holen.

Ähnlich ist es beim Ort. Mal steht dort „Remote“, mal „Berlin (Vor Ort)“, mal nur ein
Land oder gleich fünf Städte. Was davon jetzt Präsenz im Büro bedeutet, beschäftigt
uns ehrlich gesagt bis heute.

## Was ich daraus mitnehme

Den Code gibt es einmal pro Quellentyp und nicht pro Quelle, ein neuer Arbeitgeber ist
also nur eine Zeile im Sheet. Das funktioniert gut. Wie gut klarflux am Ende urteilt,
hängt aber vor allem von den Quellen ab, die am wenigsten über eine Stelle verraten.
