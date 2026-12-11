---
title: "Ein kleines Feature, ein ganzer Arbeitstag"
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring"]
---

Heute sollte klarflux eine kleine Prüfung lernen: Muss-Kriterien einer Anzeige gegen
meine No-Gos halten, etwa viel Reisen. Am Abend waren es 13 Pull Requests in vier
Stunden, ich hatte den Überblick verloren, und eine Abweichung vom
Akzeptanzkriterium war gemergt, ohne dass ich sie entschieden hatte. Kaputt war
nichts. Aber der Tag bekam ein
[Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md).

## Was dahintersteckte

Jeder KI-Schritt in klarflux war in einer eigenen Agenten-Session entstanden, jeweils
als Kopie des vorigen. Texte lesen, Stapel bilden, Antworten auswerten: bis zu viermal
vorhanden, zwei Module über 600 Zeilen. Der fünfte Schritt berührte deshalb überall
etwas. Ein Code-Review vier Tage vorher hatte genau das gefunden. Die Planung hat es
nicht gelesen.

Ich dachte, regelmäßiges Aufräumen sei vereinbart. War es nicht. Agenten spüren keine
Zeit, aber sie können Größe messen. Niemand hatte sie darum gebeten.

## Was sich geändert hat

Jede Story bekommt vorab eine Größe von S bis XL, gemessen an dem Code, den sie
berührt. Eine Abweichung ist eine Frage an mich, bevor der Pull Request entsteht. Es
arbeitet nur eine Session zur Zeit, und sie startet mit nichts als einer Issue-Nummer.

## Was ich daraus mitnehme

Aufwand zeigt sich im Code, bevor er sich im Kalender zeigt. Und eine Regel, an die
sich ein Agent halten soll, ist schwächer als ein Signal, das wir beide sehen.
