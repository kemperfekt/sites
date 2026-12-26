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

Ein Modell, das nur „Senior Consultant, Berlin“ sieht, kann nur raten. Innerhalb einer Woche sind in klarflux zu den LinkedIn-Alerts vier weitere Arten von Quellen dazugekommen. Überrascht hat mich dabei weniger der Aufwand pro Quelle als die Frage, wie unterschiedlich viel die Quellen über eine Stelle verraten. Es ist wie bei Zeugen eines Unfalls: Jeder hat etwas anderes gesehen, und am verlässlichsten berichtet, wer selbst beteiligt war.

## Vorgehen

Wir haben für jedes Format einen eigenen Leser gebaut. Die Job-Alerts von LinkedIn oder der Bundesagentur für Arbeit liefern nur Titel, Arbeitgeber, Ort und einen Link, und die Portale selbst liest klarflux nicht, weil ihre Nutzungsbedingungen das verbieten. Die Jobboards der Bewerbermanagement-Systeme (ATS) Ashby, Greenhouse und Lever haben offizielle, offene Schnittstellen mit der kompletten Anzeige. Viele Karriereseiten listen ihre Stellen in einer Sitemap mit strukturierten Daten nach schema.org, weil Googles Jobsuche genau die ausliest, sodass ein einziger Parser viele Arbeitgeber abdeckt. Remote-Jobboards wie Himalayas liefern ebenfalls Text und lassen sich nach Land abfragen.

Dahinter steht eine Regel ([ADR-0019](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0019-aggregators-and-origins.md)): Portale verteilen nur Hinweise auf Stellen, die eigentliche Stelle gehört dem Arbeitgeber. Bei Arbeitgebern, die klarflux direkt beobachtet, kommt der Text deshalb vom Original. Für Stellen aus Alerts fehlt dieser Schritt noch.

## Ergebnis

Ein neuer Arbeitgeber ist seitdem nur eine Zeile im Sheet, weil es den Code pro Format gibt und nicht pro Arbeitgeber. Offen ist dagegen recht hartnäckig der Ort: Mal steht dort „Remote“, mal „Berlin (Vor Ort)“, mal nur ein Land oder gleich fünf Städte, und was davon Präsenz im Büro bedeutet, ist noch nicht gelöst.

**Was ich daraus mitnehme:** Die Qualität einer KI-Bewertung hängt auch an der Datenquelle, nicht nur am Modell. Offizielle ATS-APIs und strukturierte Daten nach schema.org (JobPosting) sind verlässlicher als Scraping, und ein Adapter pro Format hält die Datenintegration klein.
