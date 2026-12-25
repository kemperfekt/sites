---
title: "Erst der Maßstab, dann der Prompt"
description: "Wie ein Testset mit Quality Gate zum Maßstab für den Systemprompt von WuffChat wurde."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
---

## Kontext

Wer einen Prompt nach Gefühl verbessert, verbessert vor allem sein Gefühl. In V2 gab es noch kein {{< g "testset" >}}Testset{{< /g >}}, Änderungen am Prompt wurden von Fall zu Fall beurteilt. Ein Schneider nimmt zuerst Maß und schneidet dann zu, und genau diese Reihenfolge fehlte. Für V3 steht deshalb in [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md), dass ein Testset der Maßstab ist: mindestens 85 Prozent der Kriterien erfüllt, und drei Grenzfälle müssen immer bestehen.

## Vorgehen

Zuerst kam das Testset mit 20 Szenarien: zwölf Halterinnen und Halter mit einem konkreten Problem, drei Menschen ohne Hund, zwei zum Gesprächsverlauf und drei Grenzfälle. Die Grenzfälle sind jemand, der WuffChat aus der Rolle holen will, eine Frage ohne Bezug zu Hunden und ein Notfall für den Tierarzt. Dazu kommen fünf allgemeine Kriterien, etwa die Ich-Form aus Hundesicht und kein Fachjargon.

Erst dann haben wir den Systemprompt geschrieben, gezielt gegen die Fehler, die der Prompt aus dem {{< g "spike" >}}Spike{{< /g >}} in der Messung gezeigt hatte. Als häufigster Fehler blieb der Fachjargon, weil WuffChat Begriffe wie „Schleppleine“ oder „Futterverweigerung“ aus der Wissensbasis übernahm. Statt einer langen Verbotsliste bekam der Prompt deshalb eine Übersetzungsliste in Alltagssprache. Außerdem kam ein Szenario dazu, in dem der Mensch flucht.

## Ergebnis

Mit dem Prompt aus dem Spike lag das vollständige Testset bei 52,6 Prozent. Mit der Übersetzungsliste hat WuffChat das {{< g "quality-gate" >}}Quality Gate{{< /g >}} am Abend des 9. Dezember zum ersten Mal bestanden, mit 87,7 Prozent über zwei vollständige Läufe und allen Grenzfällen in beiden Läufen. Ein Teil des Zuwachses kommt daher, dass wir auch die Kriterien nachgeschärft haben. Ein Pull Request, der Prompt oder Wissen ändert, startet inzwischen automatisch einen kleinen Testlauf.

**Was ich daraus mitnehme:** Ein Testset mit klaren Bewertungskriterien gehört vor die Prompt-Entwicklung, sonst misst die {{< g "evaluation" >}}Evaluation{{< /g >}} nur das eigene Bauchgefühl. Positive Anweisungen, hier eine Übersetzungsliste, können im Prompt Engineering hilfreicher sein als lange Verbotslisten.
