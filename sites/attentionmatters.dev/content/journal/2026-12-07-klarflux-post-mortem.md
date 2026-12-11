---
title: "Ein kleines Feature, ein ganzer Arbeitstag"
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring"]
---

Eigentlich sollte klarflux heute nur eine kleine Prüfung dazulernen: die
Muss-Kriterien einer Anzeige mit meinen No-Gos abgleichen, zum Beispiel viel Reisen.
Am Ende des Tages waren es 13 Pull Requests in etwa vier Stunden, ich hatte den
Überblick verloren, und eine Abweichung vom Akzeptanzkriterium war gemergt, ohne dass
ich darüber entschieden hatte. Kaputt war nichts, aber der Tag war mir ein
[Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md)
wert.

## Was dahintersteckte

Jeder KI-Schritt in klarflux war in einer eigenen Agenten-Session entstanden, und zwar
jeweils als Kopie des vorherigen. Das Lesen der Texte, das Bilden der Stapel und das
Auswerten der Antworten gab es dadurch bis zu viermal, und zwei Module hatten über 600
Zeilen. Ein fünfter Schritt musste also überall etwas anfassen. Ein Code-Review vier
Tage vorher hatte genau das schon gefunden, aber bei der Planung hat das niemand
berücksichtigt.

Ich bin davon ausgegangen, dass regelmäßiges Aufräumen vereinbart ist, das war es aber
nicht. Agenten haben kein Gefühl für Zeit, aber sie können messen, wie groß der Code
ist, den eine Änderung berührt. Wir hatten sie nur nie darum gebeten.

## Was sich geändert hat

Jede Story bekommt jetzt vorab eine Größe von S bis XL, gemessen an dem Code, den sie
berührt. Eine Abweichung vom Akzeptanzkriterium ist eine Frage an mich, bevor der Pull
Request entsteht. Und es arbeitet immer nur eine Session gleichzeitig, die mit nichts
als einer Issue-Nummer startet, damit ich keine Prompts mehr zwischen Chats hin und her
kopieren muss.

## Was ich daraus mitnehme

Für mich ist das ein wichtiges Learning für die Instruktionen an Agenten: Sie räumen
den Code nur dann regelmäßig auf, wenn man es ihnen sagt. Was ein erfahrenes
Entwicklungsteam nebenbei tut, passiert nicht einfach so, wenn es nicht von Anfang an
in den Regeln steht. Und wo es geht, mache ich es zusätzlich sichtbar: Inzwischen
meldet die CI Module mit mehr als 300 Zeilen, damit ich es auch merke, wenn eine
Regel mal untergeht.
