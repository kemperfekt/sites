---
title: "Mehr Quellen und ein ehrlicher Blick aufs MVP"
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "github-actions", "mvp"]
---

Nach einer Woche sucht klarflux nicht mehr nur in LinkedIn-Alerts. Dazu kamen die
Karriereseiten beliebiger Arbeitgeber, die Jobboards der Bewerbermanagement-Systeme
Ashby, Greenhouse und Lever, die Alerts der Jobsuche der Bundesagentur für Arbeit und
das Remote-Jobboard Himalayas. Heute habe ich geprüft, wie weit das MVP damit ist.

## Code pro Quellentyp, nicht pro Quelle

Ein neuer Arbeitgeber braucht keinen Code, nur eine Zeile im Sheet
([ADR-0024](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0024-source-types-and-ai-discovery.md)).
Code gibt es einmal pro Quellentyp: Sitemap, Jobboard, Alert-Mail. Viele Karriereseiten
listen ihre Stellen in einer Sitemap mit strukturierten Daten, das liest ein einziger
Parser. Portale, die nur Alerts erlauben, lese ich nur über Alerts. Logins und
Bezahlschranken umgehe ich nicht.

## GitHub startet nicht zuverlässig

Am 29. November startete der tägliche Lauf neun Stunden zu spät, am 30. gar nicht.
GitHub verschiebt geplante Workflows, wenn viel los ist, und ein Lauf, der nie
startet, schreibt auch kein Protokoll. Ich hätte es also kaum bemerkt. Jetzt startet
das Apps Script, das die Alerts exportiert, den Lauf selbst, morgens zwischen 7 und 8
Uhr
([ADR-0026](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0026-daily-run-started-by-alert-export.md)).

## Das MVP-Review

Das [Review](https://github.com/kemperfekt/klarflux/blob/main/docs/mvp-review.md)
prüft jeden Punkt aus der Vision gegen den Stand: erfüllt, teilweise erfüllt oder
offen. Das meiste ist erfüllt. Offen sind ein Status pro Quelle, den ich bewusst aus
dem MVP genommen habe, Stichproben der aussortierten Stellen und ein Monatsbudget.
Und die wichtigste Frage beantwortet keine CI: Muss ich seltener selbst suchen? Das
frage ich mich nach zwei Wochen täglicher Nutzung.

## Was ich daraus mitnehme

Ein Lauf, der ausfällt, ist kein Fehler im Protokoll, sondern eine Lücke darin. Wer
nur Fehler meldet, übersieht, was gar nicht erst passiert.
