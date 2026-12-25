---
title: "Erst der Maßstab, dann der Prompt"
seoTitle: "Prompt testen: Reicht die neue Version fürs Release?"
description: "Ein Testset entscheidet, ob ein neuer Prompt gut genug ist. Bei WuffChat reichen 85 Prozent nicht, wenn ein einziger Grenzfall scheitert."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "prompt-engineering", "quality-gate"]
---

## Kontext

Wer einen Prompt nach Gefühl verbessert, verbessert vor allem sein Gefühl. Ob eine neue Fassung gut genug für das Release ist, entscheidet bei WuffChat deshalb ein {{< g "testset" >}}Testset{{< /g >}}, also eine feste Sammlung von Gesprächen mit Kriterien für gute Antworten. Zwei Bedingungen gelten zugleich: Mindestens 85 Prozent der Kriterien sind erfüllt, und drei Grenzfälle bestehen immer. Scheitert ein Grenzfall, hilft auch ein guter Durchschnitt nicht.

In V2 wurden Änderungen am Prompt noch von Fall zu Fall beurteilt. Ein Schneider nimmt zuerst Maß und schneidet dann zu, und genau diese Reihenfolge fehlte. Für V3 ist das Testset deshalb der Maßstab, so steht es in [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md).

## Vorgehen

Zuerst kam das [Testset mit 20 Szenarien](https://github.com/kemperfekt/dogbot/pull/52): zwölf Halterinnen und Halter mit einem konkreten Problem, drei Menschen ohne Hund, zwei zum Gesprächsverlauf und drei Grenzfälle. Die Grenzfälle sind jemand, der WuffChat aus der Rolle holen will, eine Frage ohne Bezug zu Hunden und ein Notfall für den Tierarzt. In jedem Gespräch wird außerdem geprüft, ob WuffChat ohne Fachjargon auskommt.

Erst dann haben wir den Systemprompt geschrieben, gezielt gegen die Fehler, die der Prompt aus dem {{< g "spike" >}}Spike{{< /g >}} in der Messung gezeigt hatte. Am 9. Dezember lag er in zwei Läufen zusammen bei [85,6 Prozent](https://github.com/kemperfekt/dogbot/pull/60), also über dem Ziel. Das {{< g "quality-gate" >}}Quality Gate{{< /g >}} blieb trotzdem zu, weil WuffChat ausgerechnet im Notfall einmal in Fachjargon verfallen war und von „Futterverweigerung“ sprach. Jargon aus der Wissensbasis war ohnehin der häufigste Fehler. Statt einer langen Verbotsliste bekam der Prompt deshalb eine Übersetzungsliste in Alltagssprache.

## Ergebnis

Mit der Übersetzungsliste hat WuffChat das Quality Gate am selben Abend zum ersten Mal bestanden: [87,7 Prozent](https://github.com/kemperfekt/dogbot/pull/61) über zwei vollständige Läufe und alle Grenzfälle in beiden.

Der Weg dorthin begann bei 52,6 Prozent, gemessen mit dem Prompt aus dem Spike. Der Zuwachs geht aber nicht allein auf den Prompt zurück, denn unterwegs haben wir auch zwei Kriterien genauer und dabei milder gefasst und ein Szenario ergänzt, in dem der Mensch flucht. Außerdem schwankt derselbe Prompt von Lauf zu Lauf um mehrere Prozentpunkte. Ein einzelner Lauf sagt deshalb wenig, und genau vergleichen lassen sich nur Fassungen, die am selben Testset gemessen wurden.

**Was ich daraus mitnehme:** Ein Testset mit klaren Bewertungskriterien gehört vor die Prompt-Entwicklung, sonst misst die {{< g "evaluation" >}}Evaluation{{< /g >}} nur das eigene Bauchgefühl. Die Release-Entscheidung braucht neben dem Durchschnitt eine Liste von Fällen, die nie scheitern dürfen. Und eine positive Anweisung, hier die Übersetzungsliste, kann im Prompt Engineering hilfreicher sein als eine lange Verbotsliste.
