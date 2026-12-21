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

Am Anfang stand deshalb dieses Gutachten, ein [Review](https://github.com/kemperfekt/dogbot#state-and-lessons-learned-of-v2) von V2, also ein sachlicher Rückblick auf das Produkt. Jede Aussage darin verweist auf den Code beim Tag `v2-final`: was V2 erreicht hat, was nicht, warum der Agenten-Versuch gescheitert ist und welche Lessons Learned daraus folgen. Offene Punkte hat Claude mir als Fragen gestellt, statt sie zu erraten.

Auf dem Review haben wir am selben Tag in vier Pull Requests aufgebaut: eine `CLAUDE.md` mit Ziel, MVP-Definition und Leitplanken als Arbeitsregeln für die KI, die ersten sechs Architekturentscheidungen als {{< g "adr" >}}ADRs{{< /g >}} und eine CI-Pipeline mit Linter und Tests.

## Ergebnis

Am Abend stand das Fundament: Das Modell führt das Gespräch statt einer Zustandsmaschine, im MVP gibt es keine Vektordatenbank, Schlüssel liegen nur auf dem Server, und ein {{< g "testset" >}}Testset{{< /g >}} mit dem Ziel von 85 Prozent ist der Maßstab für Qualität.

Im Nachhinein haben sich die ADRs recht schnell bezahlt gemacht, denn zwei davon haben sich geändert: WuffChat läuft inzwischen auf meiner Plattform fruehlux statt auf Scalingo, und das Sprachmodell kommt von OpenAI statt von Anthropic. Beide Wechsel stehen als neue ADR neben der alten, sodass nachvollziehbar bleibt, was sich wann und warum geändert hat.

An einer Stelle hinkt das Bild: Ein Gutachten über ein Haus bleibt lange gültig. Die Entscheidungen für eine Software ändern sich dagegen schnell, und deshalb steht jede einzelne als eigenes Dokument im Repository.

**Was ich daraus mitnehme:** Ein Review mit belegten Lessons Learned verhindert, dass ein Umbau die alten Fehler wiederholt. Architecture Decision Records zahlen sich vor allem dann aus, wenn sich eine Entscheidung ändert, weil die alte Begründung erhalten bleibt und die neue sie ausdrücklich ablöst.
