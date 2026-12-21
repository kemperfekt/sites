---
title: "Zwei Kurswechsel an einem Tag"
description: "Wie zwei neue ADRs Hosting und Sprachmodell von WuffChat geändert haben, ohne die alten Entscheidungen zu überschreiben."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
---

## Kontext

Ein Kurswechsel ist am billigsten, bevor es Code gibt, so wie ein Schiff seinen Kurs am leichtesten im Hafen ändert, solange noch keine Ladung an Bord ist. Im November hatten wir als Architekturentscheidung ({{< g "adr" >}}ADR{{< /g >}}) festgehalten, dass WuffChat wie V2 auf Scalingo läuft und ein Modell von Anthropic nutzt. Bis zum 8. Dezember hatte sich das Ziel aber geändert: Meine Anwendungen sollen auf fruehlux laufen, meiner eigenen {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Plattform bei Hetzner. Anwendungscode, API-Konto und Schlüssel gab es zu diesem Zeitpunkt noch nicht.

## Vorgehen

Wir haben die alten Entscheidungen nicht geändert, sondern durch neue abgelöst, sodass beide mit ihrer Begründung stehen bleiben.

[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) verlegt das Hosting auf fruehlux, mit einer klaren Aufteilung: dogbot baut und testet ein Container-Image, und fruehlux liefert es per {{< g "gitops" >}}GitOps{{< /g >}} aus, also direkt aus dem Git-Repository, ohne Deployment von Hand. Starten und Stoppen ist damit eine Änderung in Git. Für Absprachen zwischen den Projekten haben wir einen Ordner im dogbot-Repository angelegt, in dem fruehlux Fragen stellt und dogbot sie per Pull Request beantwortet.

[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) legt am selben Abend fest, dass WuffChat und der Bewerter der {{< g "evaluation" >}}Evaluation{{< /g >}} über die OpenAI-API laufen, mit einem Konto, einem Schlüssel und einem Ausgabenlimit.

## Ergebnis

Beide Wechsel kosteten keine Nacharbeit, weil sie vor der ersten Zeile Anwendungscode kamen. Der Preis steht in den ADRs: Der MVP von WuffChat hängt seitdem an den Stories von fruehlux, und Entwicklung und Betrieb laufen über zwei Anbieter mit getrennten Rechnungen. Dafür wurde WuffChat zum ersten echten Testfall für fruehlux, und seit dem 9. Dezember läuft es dort.

An einer Stelle hinkt das Bild vom Schiff: Wer den Kurs ändert, lässt den alten hinter sich. Ein abgelöster ADR bleibt dagegen mit seiner Begründung im Repository stehen.

**Was ich daraus mitnehme:** Eine geänderte Architekturentscheidung bekommt einen neuen ADR, der den alten ablöst (superseded), statt ihn zu überschreiben. So bleibt die Historie lesbar, und die Konsequenzen der neuen Entscheidung stehen offen da, auch die unbequemen.
