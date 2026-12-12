---
title: "Zwei Kurswechsel an einem Tag"
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
---

## Kontext

Im November hatten wir für V3 festgehalten, dass WuffChat wie V2 auf Scalingo läuft
und ein Modell von Anthropic nutzt, beides als Architekturentscheidung (ADR). Am
8. Dezember waren noch kein Anwendungscode, kein API-Konto und kein Schlüssel
vorhanden. Inzwischen hatte sich aber das Ziel geändert: Meine eigenen Anwendungen
sollen auf fruehlux laufen, meiner Kubernetes-Plattform bei Hetzner, die komplett aus
Code entsteht.

## Vorgehen

Statt die alten Entscheidungen zu ändern, haben wir sie durch neue abgelöst, sodass
beide mit ihrer Begründung stehen bleiben.
[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md)
verlegt das Hosting auf fruehlux, mit einer klaren Aufteilung: dogbot baut und testet
ein Container-Image, fruehlux liefert es per GitOps aus, also aus dem Git-Repository
heraus, ohne dass jemand von Hand deployt. Starten und Stoppen ist eine Änderung in
Git. Für die Abstimmung zwischen den beiden Projekten haben wir einen Ordner im
dogbot-Repository angelegt, in dem fruehlux Fragen stellt und dogbot sie per Pull
Request beantwortet, etwa zur Container-Registry oder dazu, wie neue Versionen
ankommen.
[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md)
legt am selben Abend fest, dass WuffChat und auch der Bewerter der Evaluation über die
OpenAI-API laufen, mit einem Konto, einem Schlüssel und einem Ausgabenlimit.

## Ergebnis

Beide Wechsel kosteten keine Nacharbeit, weil sie vor der ersten Zeile Anwendungscode
kamen. Der Preis steht in den ADRs: Der MVP von WuffChat hängt seitdem an den
Stories von fruehlux, und Entwicklung und Betrieb laufen über zwei Anbieter mit
getrennten Rechnungen. Dafür wurde WuffChat zum echten Testfall für fruehlux, und
seit dem 9. Dezember läuft es dort.
