---
title: "Ein kleines Feature, ein ganzer Arbeitstag"
date: 2026-12-07
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "post-mortem", "agentic-engineering", "refactoring", "arbeitsweise"]
---

Heute wollte ich klarflux eine kleine Prüfung beibringen: Muss-Kriterien aus der
Stellenanzeige gegen meine No-Gos halten, etwa Präsenz weit weg von zu Hause oder
viel Reisen. Am Abend waren es 13 Pull Requests in etwa vier Stunden, ich hatte den
Überblick verloren, und eine Abweichung vom Akzeptanzkriterium war gemergt, ohne dass
ich sie entschieden hatte. Nichts war kaputt. Aber der Tag verdiente ein
[Post-Mortem](https://github.com/kemperfekt/klarflux/blob/main/docs/postmortems/0002-must-have-check-effort-and-overview.md).

## Was dahintersteckte

**Kopierter Code.** Jeder KI-Schritt war in einer eigenen Session entstanden, jeweils
als Kopie des vorigen. Lesen der Stellentexte, Stapelbildung, Auswerten der Antworten:
bis zu viermal vorhanden, zwei Module über 600 Zeilen. Ein fünfter Schritt berührte
deshalb viele Stellen.

**Bekanntes nicht genutzt.** Ein Code-Review vier Tage vorher hatte genau das gefunden
und empfohlen, vor dem nächsten KI-Schritt aufzuräumen. Die Planung hat es nicht
gelesen.

**Keine Regel fragte nach Aufwand.** Ich dachte, regelmäßiges Refactoring sei
vereinbart. Es war nicht vereinbart. Agenten spüren keine Zeit, aber sie können Größe
messen. Niemand hatte sie darum gebeten.

**Ich wurde zum Boten.** Ich habe Prompts zwischen Chats kopiert und
Umsetzungsfragen entschieden, für die ich Rat gebraucht hätte. Das ist nicht die
Rolle, die ich als Architekt haben will.

## Was sich geändert hat

Jede Story bekommt vor dem Bau eine Größe, von S bis XL, gemessen an den Modulen, die
sie berührt. XL wird geteilt. Eine Abweichung vom Akzeptanzkriterium ist eine Frage an
mich, bevor der Pull Request entsteht. Es arbeitet nur noch eine Session zur selben
Zeit, und jede beginnt mit nichts als einer Issue-Nummer, statt mit einem Prompt, den
ich hineinkopiere. Inzwischen meldet die CI außerdem Module über 300 Zeilen.

## Was ich daraus mitnehme

Das Refactoring hat nebenbei einen echten Fehler gefunden: Zwei KI-Schritte lasen
Texte ohne API-Schlüssel und konnten deshalb auf den bloßen Titel zurückfallen.
Aufräumen lohnt sich, aber es gehört in den Plan, nicht in den Nachmittag.
