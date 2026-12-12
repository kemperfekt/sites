---
title: "Erst das Testset, dann der Prompt"
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
---

## Kontext

In V2 habe ich Änderungen am Prompt nach Gefühl beurteilt. Für V3 steht in
[ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md),
dass ein Testset der Maßstab ist: mindestens 85 Prozent der Kriterien erfüllt, und
drei Grenzfälle müssen immer bestehen.

## Vorgehen

Zuerst kam das Testset mit 20 Szenarien: zwölf Halterinnen und Halter mit einem
konkreten Problem, drei Menschen ohne Hund, zwei zum Gesprächsverlauf und drei
Grenzfälle, nämlich jemand, der WuffChat aus der Rolle holen will, eine Frage ohne
Bezug zu Hunden und ein Notfall für den Tierarzt. Dazu kommen fünf allgemeine
Kriterien, etwa Ich-Form aus Hundesicht, kein Fachjargon und keine Wiederholungen.
Dann kam der Systemprompt, gezielt gegen die Fehler, die der Prompt aus dem Spike in
der Messung gezeigt hatte. Als häufigster Fehler blieb danach der Fachjargon übrig,
weil WuffChat Begriffe wie „Schleppleine“ oder „Futterverweigerung“ aus der
Wissensbasis übernommen hat. Statt einer langen Verbotsliste bekam der Prompt deshalb
eine Übersetzungsliste in Alltagssprache. Außerdem kam ein Szenario dazu, in dem der
Mensch flucht.

## Ergebnis

Mit dem Prompt aus dem Spike lag der kleine Testlauf bei 64 Prozent. Mit der
Übersetzungsliste hat WuffChat das Quality Gate am Abend des 9. Dezember zum ersten
Mal bestanden, mit 87,7 Prozent über zwei vollständige Läufe und allen Grenzfällen
in beiden Läufen. Die Läufe haben zusammen etwa 1,46 Dollar gekostet. Seitdem startet
jede Änderung an Prompt oder Wissen automatisch eine Messung, bevor sie gemergt wird.
