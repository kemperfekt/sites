---
title: "Eine Hausordnung für KI-Sessions"
description: "Wie fruehlux Arbeitsregeln für KI-Sessions in CLAUDE.md, CONTRIBUTING.md und einem einzigen Check-Skript festhält, als Teil einer kleinen Software Factory."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
---

## Kontext

Was nur im Chat steht, muss jede neue Session wieder lernen. Es ist wie in einem Mietshaus, in dem die Regeln nur mündlich weitergegeben werden: Jeder neue Mieter erfährt sie anders oder gar nicht, bis jemand eine Hausordnung ins Treppenhaus hängt. In fruehlux arbeite ich so, dass Claude umsetzt und ich entscheide und prüfe, aber viele Absprachen dazu standen bisher nur im Chat. In meinem zweiten Projekt klarflux war diese Arbeitsweise schon recht ausgereift, und Story 2 sollte sie bewusst übernehmen: Was sich in zwei Projekten bewährt, wird ein gemeinsamer Baustein meiner kleinen Software Factory.

## Vorgehen

Wir haben die Regeln dorthin geschrieben, wo jede Session sie findet. Die `CLAUDE.md` enthält die harten Regeln, etwa keine Secrets und keine manuellen Änderungen an der Infrastruktur, und die Arbeitsweise: erst erklären, dann bauen, eine Frage nach der anderen. Die `CONTRIBUTING.md` beschreibt, wie eine Idee zur Änderung wird, mit Definition of Ready und Definition of Done. Fertig ist eine Story erst, wenn sich ihre Infrastruktur aus Code anlegen und wieder abbauen lässt und ich sie erklären kann.

ADR-0012 führt eine Liste der Bausteine, die fruehlux mit anderen Projekten teilt, mit Herkunft und Abweichungen, und jeder Pull Request sagt, ob er einen davon berührt. Alle Prüfungen haben mit `tools/check.sh` einen einzigen Einstiegspunkt, sodass lokal, im Pre-commit-Hook und in der CI dasselbe läuft. Werkzeuge laufen in festen Versionen, und Updates kommen wöchentlich per Dependabot.

## Ergebnis

Eine neue Session startet jetzt mit denselben Regeln wie die letzte, und die CI prüft, was sich prüfen lässt. Eine Lücke zeigte sich allerdings sofort: In meinen Cloud-Sessions vom Smartphone laufen die Pre-commit-Hooks gar nicht. Verbindlich ist deshalb die CI, und wie Prüfungen auch dort zuverlässig früh greifen, schaue ich mir nach dem MVP an.

An einer Stelle hinkt das Bild: Eine Hausordnung liest kaum ein Mieter. Claude liest die `CLAUDE.md` dagegen zu Beginn jeder Session, und was sich prüfen lässt, prüft zusätzlich die CI.

**Was ich daraus mitnehme:** Bei der Arbeit mit KI-Agenten gehören Regeln als Docs-as-Code ins Repository, und eine Kontrolle wirkt erst, wenn sie automatisiert ist. Ein einziges Check-Skript für lokal und CI verhindert, dass beide auseinanderlaufen, und eine Liste gemeinsamer Bausteine hält mehrere Projekte auf derselben Linie.
