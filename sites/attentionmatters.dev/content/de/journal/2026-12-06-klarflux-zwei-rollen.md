---
title: "Zwei Paar Augen sehen mehr als eins"
description: "Wie ein Claude-Skill mit getrennten Rollen für Erstellung und Passungsprüfung die Nacharbeit an Bewerbungsunterlagen senken soll."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "bewerbung", "review"]
---

## Kontext

Mehr Regeln machen einen Text nicht besser, wenn derselbe Blick schreibt und prüft. klarflux hilft mir beim Schreiben von Anschreiben und Lebenslauf, mit einem Skill, den ich in einer Claude-Session aufrufe, und jede Aussage muss sich auf einen Eintrag in meinem Erfahrungsinventar stützen. Trotzdem habe ich an jedem Entwurf noch ein bis zwei Stunden nachgearbeitet. Zwei Ursachen zeigten sich: Das Anschreiben begann oft mit einer über zehn Jahre alten Geschichte, und die Passung zur Stelle wurde erst ganz am Ende geprüft, als die Entwürfe schon fertig vor mir lagen.

## Vorgehen

Wir haben den Skill deshalb in zwei getrennte Rollen geteilt, jede mit eigener Beschreibung ([ADR-0031](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0031-writer-agent-and-recruiter-review.md)). Vorab sammelt die Session alles ein und schreibt ein kurzes Briefing mit drei oder vier Kernanforderungen, also dem, was die Rolle wirklich braucht, statt der ganzen Liste aus der Anzeige.

Die erste Rolle erstellt die Unterlagen nur aus diesem Briefing. Die zweite prüft sie auf Passung, ungefähr so, wie es jemand tut, der viele Bewerbungen sichtet: Wie wirkt das in den ersten Sekunden, ist jede Kernanforderung belegt, und stehen die jüngsten Stationen vorne? Beide Rollen starten mit frischem Kontext, damit die Prüfung nicht schon weiß, was sich die Erstellung gedacht hat. Verbesserungen gehen höchstens zweimal zurück an die Erstellung, und fehlt ein Fakt, fragt mich die Session, eine Frage nach der anderen.

## Ergebnis

Ich bekomme die Entwürfe erst zu sehen, wenn beide Rollen fertig sind, und lese sie dann selbst noch einmal genau, bevor irgendetwas rausgeht. Streng genommen sind es mit meinen also drei Paar Augen. Ob die Nacharbeit dadurch wirklich sinkt, ist noch eine Hypothese, deshalb messe ich sie nach jeder Bewerbung.

An einer Stelle hinkt das Bild: Zwei Paar Augen gehören meist zwei Menschen. Hier ist es dasselbe Modell in zwei Rollen, unabhängig ist die Prüfung also nur so weit, wie der Kontext getrennt ist.

**Was ich daraus mitnehme:** Ein Generator-Critic-Muster mit getrenntem Kontext für Erstellung und Review findet mehr als ein einzelner Prompt mit immer mehr Regeln. Ein kurzes Briefing mit wenigen Kernanforderungen ist dabei der eigentliche Hebel, weil beide Rollen am selben Maßstab arbeiten. Der Mensch bleibt die letzte Prüfung (Human in the Loop).
