---
title: "Jede Quelle weiß etwas anderes über eine Stelle"
description: "Wie Job-Alerts, ATS-Schnittstellen, schema.org-Daten und Remote-Jobboards klarflux unterschiedlich viel über eine Stelle verraten."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
---

## Kontext

Ein Modell, das nur „Senior Consultant, Berlin“ sieht, kann nur raten. Innerhalb einer Woche sind in klarflux zu den LinkedIn-Alerts vier weitere Arten von Quellen dazugekommen. Überrascht hat mich dabei weniger der Aufwand pro Quelle als die Frage, wie unterschiedlich viel die Quellen über eine Stelle verraten. Es ist wie bei Zeugen eines Unfalls: Jeder hat etwas anderes gesehen, und am verlässlichsten berichtet, wer selbst dabei war.

## Vorgehen

Wir haben für jeden Quellentyp genau einen Leser gebaut. Die Job-Alerts von LinkedIn oder der Bundesagentur für Arbeit liefern nur Titel, Arbeitgeber, Ort und einen Link, und die Portale selbst liest klarflux nicht, weil ihre Nutzungsbedingungen das verbieten. Die Jobboards der Bewerbermanagement-Systeme (ATS) Ashby, Greenhouse und Lever haben offizielle, offene Schnittstellen mit der kompletten Anzeige. Viele Karriereseiten listen ihre Stellen in einer Sitemap mit strukturierten Daten nach schema.org, weil Googles Jobsuche genau die ausliest, sodass ein einziger Parser viele Arbeitgeber abdeckt. Remote-Jobboards wie Himalayas liefern Text, aber auch Stellen, die nur in den USA oder in Asien offen sind, und die sortiert klarflux vor dem Speichern aus.

Daraus folgte eine Regel ([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0019-aggregators-and-origins.md)): Portale verteilen nur Hinweise auf Stellen, die eigentliche Stelle gehört dem Arbeitgeber. Wo es möglich ist, holt klarflux den Text deshalb beim Original.

## Ergebnis

Ein neuer Arbeitgeber ist seitdem nur eine Zeile im Sheet, weil es den Code einmal pro Quellentyp gibt und nicht pro Quelle. Offen ist dagegen recht hartnäckig der Ort: Mal steht dort „Remote“, mal „Berlin (Vor Ort)“, mal nur ein Land oder gleich fünf Städte, und was davon Präsenz im Büro bedeutet, beschäftigt uns bis heute.

An einer Stelle hinkt das Bild von den Zeugen: Sie widersprechen sich oft, die Quellen einer Stelle ergänzen sich dagegen meistens. Deshalb führt klarflux sie zusammen, statt sich für eine zu entscheiden.

**Was ich daraus mitnehme:** Die Qualität einer KI-Bewertung hängt an der schwächsten Datenquelle, nicht am Modell. Offizielle ATS-APIs und strukturierte Daten nach schema.org (JobPosting) sind verlässlicher als Scraping, und ein Adapter pro Quellentyp hält die Datenintegration klein.
