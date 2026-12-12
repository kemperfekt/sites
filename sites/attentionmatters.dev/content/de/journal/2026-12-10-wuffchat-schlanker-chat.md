---
title: "Ein Chat ohne Framework"
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit"]
---

## Kontext

WuffChat brauchte eine Oberfläche im Browser. Aus V2 gab es ein React-Frontend, das
aber für die alte Zustandsmaschine und ihre Schnittstellen gebaut war, mit npm, einem
Build-Schritt und eigenen Abhängigkeiten, die man aktuell halten muss. V3 hat nur noch
eine Schnittstelle: Nachricht schicken, Antwort bekommen.

## Vorgehen

Ich habe mich für eine neue, so schlanke Oberfläche wie möglich entschieden
([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)):
eine statische Seite aus HTML, CSS und einfachem JavaScript, ohne Framework, ohne npm
und ohne Build-Schritt. Die Seite liefert die Chat-API selbst aus, aus demselben
Container. Damit gibt es keine zweite Auslieferung und keine Freigaben zwischen
verschiedenen Domains. Im Browser liegt nur die Kennung des Gesprächs, der Verlauf
bleibt auf dem Server. Antworten werden als reiner Text angezeigt, nie als HTML, und
eine strenge Content Security Policy erlaubt nur Inhalte von der eigenen Adresse.

## Ergebnis

Am Morgen des 11. Dezember war die Seite fertig, mit hellem und dunklem Modus und für
das Smartphone ausgelegt. Tests prüfen, dass das Skript nur mit der eigenen
Schnittstelle spricht und keine Schlüssel in den ausgelieferten Dateien stehen. Es
gibt keine Frontend-Toolchain, die gepflegt oder auf Sicherheitslücken geprüft werden
muss. Der Preis steht im ADR: Mit einfachem JavaScript bleibt die Oberfläche bei
Nachrichtenliste, Eingabe und Hinweisen, und alles Aufwendigere bräuchte eine neue
Entscheidung.
