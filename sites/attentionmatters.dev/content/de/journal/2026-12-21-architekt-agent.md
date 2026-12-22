---
title: "Wer räumt hinter den Agenten auf?"
description: "Wie ein Architekt-Agent Reste, Widersprüche und fehlende Tests findet, die der CI nicht auffallen, und warum ein Mensch über jeden Fund entscheidet."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
---

## Kontext

Wenn Agenten schnell bauen, bleibt schnell etwas liegen. In meinen Projekten schreibt überwiegend Claude den Code, und die CI prüft jede Änderung. Sie findet aber nur, wofür es eine Regel gibt. Dass der Code eines Experiments nach der Entscheidung noch im Repository liegt oder eine README einen veralteten Stand beschreibt, fällt ihr nicht auf. Einzeln ist das harmlos, zusammen macht es ein Repository unzuverlässig, denn auch der nächste Agent liest dort nach und hält es für richtig.

## Vorgehen

Im Unternehmen gibt es für solche Fälle die interne Revision. Sie prüft nicht jeden einzelnen Vorgang, sondern schaut mit Abstand auf das Ganze, schreibt einen Bericht und überlässt die Entscheidung der Geschäftsleitung. Diese Rolle übernimmt bei uns ein Architekt-Agent: Er sucht nach Resten, Widersprüchen und Lücken, und ich entscheide, was aufgeräumt wird.

## Ergebnis

Schon der erste Bericht hat echte Reste gefunden. In fruehlux standen sechs Architekturentscheidungen noch als Vorschlag da, obwohl sie bereits angenommen und umgesetzt waren. In WuffChat lag noch der Code eines abgeschlossenen Spikes, also eines kurzen Experiments. Wir haben ihn entfernt, rund 500 Zeilen. Die README dieser Website kündigte einen Link zum Chat an, den es bereits gab.

Warum sich der zweite Blick lohnt, zeigt ein anderer Fund besonders gut. Eine feste Regel dieser Website lautet, dass ihre Seiten nichts von fremden Servern laden. Ein Skript prüft das bei jeder Änderung, für das Skript selbst gab es aber keinen Test. Wäre es kaputtgegangen, hätte die CI weiter Grün gezeigt. Jetzt bauen Tests absichtlich fehlerhafte Seiten und stellen sicher, dass die Prüfung sie ablehnt.

Eine der Korrekturen kam bereits als Pull Request aus einem solchen Bericht, nachdem ich den Fund freigegeben hatte. Eine feste Prüfung weist dabei Änderungen an Regeln, Workflows, Prompts und Abhängigkeiten zurück, und ein solcher Pull Request wird nicht von selbst gemergt. Auch ein Sprachmodell, das andere prüft, kann sich irren, deshalb bleibt die Entscheidung bei mir.

**Was ich daraus mitnehme:** Ein Qualitäts-Agent ersetzt keine CI, sondern ergänzt sie, so wie die Revision die laufenden Kontrollen ergänzt. Wofür es eine klare Regel gibt, das gehört in einen deterministischen Check, und der braucht selbst einen Test. Für alles, was ein Urteil verlangt, etwa veraltete Dokumentation oder toter Code, eignet sich ein Agent, der Funde meldet und die Entscheidung einem Menschen überlässt (Human in the Loop).
