---
title: "Warum ich klarflux baue"
date: 2026-11-24
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "jobsuche", "adr", "mvp"]
---

Jobsuche besteht aus drei anstrengenden Dingen: passende Stellen finden, jede gegen
die eigene Erfahrung prüfen und dann eine Bewerbung schreiben. Bisher habe ich das
mit einem Chat-Assistenten erledigt. Das ging, aber es war undurchsichtig: Welche
Quellen hat er wirklich durchsucht? Warum passt eine Stelle? Und irgendwann war das
Nutzungslimit erreicht.

klarflux soll das transparent, nachprüfbar und günstig machen. Heute steht das
[Repository](https://github.com/kemperfekt/klarflux) mit Fundament und CI.

## Drei Stufen, eine Entscheidung beim Menschen

Jede Stelle läuft durch drei Stufen. Die **Suche** findet täglich neue Stellen. Die
**Grobqualifizierung** sortiert aus, was grundsätzlich nicht passt. Die
**Feinqualifizierung** prüft den Rest im Dialog mit mir. Jede Stufe gibt weniger,
aber bessere Stellen weiter.

Entscheiden tut klarflux nichts. Es kann keine Bewerbung und keine Nachricht
verschicken, und eine neue Regel wirkt erst, wenn ich sie freigebe
([ADR-0008](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0008-human-approval-for-decisions.md)).

## Klein anfangen, beim Engpass

Das MVP baut nur die ersten beiden Stufen
([ADR-0012](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0012-mvp-starts-with-retrieval.md)).
Der Engpass war nicht die Bewertung, sondern die Suche: Der Chat fand nur einen Teil
der Stellen und konnte nicht zuverlässig nur neue verarbeiten. Die Oberfläche ist
ein Google Sheet, die Laufzeit GitHub Actions. Keine eigene App, kein Server.

## Datenschutz von Anfang an

klarflux arbeitet mit Lebenslauf, Bewerbungen und Gehaltsvorstellungen. Nichts davon
gehört ins Repository. Tests laufen mit einer erfundenen Testperson, und die CI prüft
jede Änderung auf persönliche Daten
([ADR-0011](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0011-privacy-by-design.md)).
In den Logs stehen nur Zahlen, Dauern und Fehlertypen, nie Inhalte.

## Was ich daraus mitnehme

Elf Architekturentscheidungen standen fest, bevor eine Zeile Fachcode existierte.
Das fühlt sich bürokratisch an. Aber jede Session, die später an klarflux arbeitet,
liest dieselben Regeln, statt sie im Chat neu zu verhandeln.
