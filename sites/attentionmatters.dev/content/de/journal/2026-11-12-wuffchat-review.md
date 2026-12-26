---
title: "Ein Gutachten vor dem Umbau"
description: "Warum ein Review von WuffChat V2 mit Lessons Learned und ADRs vor der ersten Zeile Code für V3 stand."
date: 2026-11-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "review", "adr", "ci", "lessons-learned"]
---

## Kontext

WuffChat gab es schon einmal, und für Version 3 wollte ich zuerst wissen, worauf ich aufbaue. Die Version 2 lief ab Mai 2025 auf Scalingo, mit einer Zustandsmaschine als fest programmiertem Gesprächsablauf und einer Vektordatenbank für das Wissen. Ein Versuch, das durch eine selbst gebaute Agenten-Logik zu ersetzen, wurde im Sommer 2025 abgebrochen, und Ende 2025 habe ich V2 abgeschaltet.

Wer ein altes Haus umbaut, lässt zuerst einen Gutachter durch den Bestand gehen: Was trägt, was ist marode, und was hat schon beim letzten Umbau nicht funktioniert? Erst danach zeichnet der Architekt den neuen Plan.

## Vorgehen

Am Anfang stand deshalb dieses Gutachten, ein [Review](https://github.com/attentionmatters-dev/dogbot#state-and-lessons-learned-of-v2) von V2, also ein sachlicher Rückblick auf das Produkt. Die Aussagen darin verweisen, wo möglich, auf den Code beim Tag `v2-final`: was V2 erreicht hat, was nicht, warum der Agenten-Versuch gescheitert ist und welche Lessons Learned daraus folgen. Offene Punkte hat Claude mir als Fragen gestellt, statt sie zu erraten.

Auf dem Review haben wir am selben Tag in drei Pull Requests aufgebaut: eine `CLAUDE.md` mit Ziel, MVP-Definition und Leitplanken als Arbeitsregeln für die KI, die ersten sechs Architekturentscheidungen als {{< g "adr" >}}ADRs{{< /g >}} und eine CI-Pipeline mit Linter und Tests.

## Ergebnis

Am Abend stand das Fundament, zunächst als Entscheidungen: Das Modell soll das Gespräch führen statt einer Zustandsmaschine, im MVP ist keine Vektordatenbank vorgesehen, Schlüssel gehören nur auf den Server, und ein {{< g "testset" >}}Testset{{< /g >}} mit dem Ziel von 85 Prozent wird der Maßstab für Qualität.

Im Nachhinein haben sich die ADRs recht schnell bezahlt gemacht, denn zwei davon haben sich im Dezember geändert: WuffChat läuft inzwischen auf meiner Plattform fruehlux statt auf Scalingo, und das Sprachmodell kommt von OpenAI statt von Anthropic. Beide Wechsel stehen als neuer ADR neben dem alten, sodass nachvollziehbar bleibt, was sich wann und warum geändert hat.

**Was ich daraus mitnehme:** Ein Review mit belegten Lessons Learned hilft, die alten Fehler beim Umbau nicht zu wiederholen. Architecture Decision Records zahlen sich vor allem dann aus, wenn sich eine Entscheidung ändert, weil die alte Begründung erhalten bleibt und die neue sie ausdrücklich ablöst.
