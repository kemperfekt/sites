---
title: "klarflux ist öffentlich, und eine Kontrolle lief nie"
date: 2026-12-03
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "open-source", "sicherheit", "post-mortem", "ci"]
---

Das [Repository von klarflux](https://github.com/kemperfekt/klarflux) ist seit heute
öffentlich, unter MIT-Lizenz. Es soll ein Referenzprojekt sein, das andere lesen und
weiterverwenden können. Der Weg dahin hat eine Lücke aufgedeckt, die ich lieber
früher gefunden hätte.

## Erst prüfen, dann öffnen

klarflux arbeitet mit sehr persönlichen Daten. Deshalb war das Repository privat, bis
eine Prüfung bestätigt: Weder der aktuelle Stand noch die Git-Historie noch die
CI-Logs enthalten persönliche Daten
([ADR-0029](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0029-repository-made-public-after-readiness-review.md)).
Dazu kamen ein Regelwerk für `main`, das direkte Pushes verhindert und grüne Checks
verlangt, und eine `SECURITY.md` für vertrauliche Meldungen von Sicherheitslücken.

## Die Kontrolle, die nie lief

Zwei Tage vorher wollte eine Session die lokalen Prüfungen installieren, wie es die
Regeln verlangen. Der erste Commit scheiterte: Der Secret-Scanner gitleaks braucht
Downloads, die in den Cloud-Sessions gesperrt sind. Bis dahin waren rund 70 Commits
ohne diesen Fehler auf `main` gelandet. Die Hooks liefen also mit großer
Wahrscheinlichkeit nie.

Ich arbeite vom Smartphone, jeder Commit entsteht in einer Agenten-Session. Die Hooks
waren für einen lokalen Rechner gedacht, den es in meinem Alltag gar nicht gibt.
Schaden ist keiner entstanden, denn jeder Pull Request lief durch die CI mit
Secret-Scan. Aber die Doku behauptete einen Schutz, der nicht existierte. Das steht
jetzt im
[Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0001-local-checks-not-running.md).

## Was ich daraus mitnehme

Eine dokumentierte Kontrolle ist noch keine wirksame. Für jede Prüfung, die ich
vereinbare, vereinbare ich jetzt auch, woran ich sehe, dass sie gelaufen ist.
Verbindlich ist die CI, weil sie in jedem Pull Request sichtbar ist.
