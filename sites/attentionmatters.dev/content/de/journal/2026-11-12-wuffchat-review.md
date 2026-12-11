---
title: "Erst das Review, dann der Umbau"
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci"]
---

## Kontext

WuffChat gab es schon einmal. Die Version 2 lief ab Mai 2025 auf Scalingo, mit einem
fest programmierten Gesprächsablauf, also einer Zustandsmaschine, und einer
Vektordatenbank für das Wissen. Ein erster Versuch, das mit einer selbst gebauten
Agenten-Logik zu ersetzen, wurde im Sommer 2025 abgebrochen, und Ende 2025 habe ich
V2 aus Kostengründen abgeschaltet. Für Version 3 wollte ich im bestehenden Repository
weitermachen, aber vorher wissen, worauf ich aufbaue.

## Vorgehen

Am 12. November haben wir das an einem Tag in vier Pull Requests vorbereitet. Zuerst
kam ein [Review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2)
von V2, jede Aussage mit einem Link auf den Code beim Tag `v2-final`: was V2 erreicht
hat, was nicht, warum der erste Agenten-Versuch gescheitert ist und welche Lessons
Learned daraus folgen. Offene Punkte hat Claude mir dabei als Fragen gestellt, statt
sie zu raten. Danach kamen die Struktur für V3 mit einer `CLAUDE.md`, also den
Arbeitsregeln für die KI mit Ziel, MVP-Definition und Leitplanken, dann die ersten
sechs Architekturentscheidungen als ADRs und zum Schluss eine CI-Pipeline mit Linter
und Tests.

## Ergebnis

Am Abend stand das Fundament: Das Modell führt das Gespräch statt einer
Zustandsmaschine, es gibt keine Vektordatenbank im MVP, Schlüssel liegen nur auf dem
Server, und ein Testset ist der Maßstab für Qualität, mit dem Ziel von mindestens 85
Prozent. Die ADRs haben sich später als nützlich erwiesen, weil sich zwei davon
geändert haben: Gehostet wird WuffChat inzwischen auf meiner eigenen Plattform
fruehlux statt auf Scalingo, und das Sprachmodell kommt von OpenAI statt von
Anthropic. Beide Wechsel stehen als neue ADR mit Begründung neben der alten, sodass
man nachvollziehen kann, was sich wann und warum geändert hat.
