---
title: "Die Architektur stand, nur die Quote fehlte"
description: "Warum Claude über Vertex AI an einer fehlenden Quote scheiterte und klarflux noch am selben Tag per neuem ADR auf die Anthropic-API wechselte."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
---

## Kontext

Eine Architekturentscheidung ist erst entschieden, wenn der erste echte Aufruf funktioniert. Für die Bewertung neuer Stellen in klarflux wollte ich Claude Haiku über Vertex AI nutzen, also über Googles KI-Plattform ([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)). Das wirkte elegant, weil die schlüssellose Anmeldung bei Google schon stand, die Verarbeitung in der EU geblieben wäre und kein weiterer Anbieter nötig gewesen wäre.

Es war wie bei einem Neubau, dessen Plan genehmigt ist und dessen Leitungen schon liegen. Ob der Netzbetreiber den Strom tatsächlich freischaltet, zeigt sich aber erst beim ersten Einschalten.

## Vorgehen

Jeder Aufruf kam mit `429 RESOURCE_EXHAUSTED` zurück, und das lag nicht an zu vielen Anfragen. Ein neues Google-Cloud-Projekt hat für Modelle von Partnern wie Anthropic schlicht keine Quote. Ich habe eine beantragt, und Google hat abgelehnt, weil Projekt und Abrechnungskonto noch zu neu waren.

Am selben Tag haben wir deshalb auf die Anthropic-API umgestellt, mit Prepaid-Guthaben und einem Ausgabenlimit in der Konsole als harter Grenze ([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)). Dafür gibt es nun doch einen API-Schlüssel als Secret, und die Verarbeitung bleibt nicht zwingend in der EU, was ich für meine persönliche Nutzung vertretbar finde. Die Änderungen in Google Cloud haben wir wieder zurückgebaut, damit dort keine ungenutzten Berechtigungen liegen bleiben.

## Ergebnis

Seit dem 27. November bewertet ein Sprachmodell jede neue Stelle und schätzt ein, ob die Rolle grob zu mir passt. Welcher Anbieter das übernimmt, ist eine Einstellung und kein Code mehr, und der Adapter für Vertex AI bleibt im Repository, falls die Quote irgendwann doch kommt.

An einer Stelle hinkt das Bild: Beim Hausbau wechselt man den Netzbetreiber nicht an einem Nachmittag. Bei einem Sprachmodell ging das, weil der Zugang zum Anbieter hinter einer Schnittstelle im Code lag.

**Was ich daraus mitnehme:** Quoten und Freischaltungen bei Cloud-Anbietern gehören in die Architekturentscheidung, nicht erst in den ersten Test. Ein Provider-Adapter hinter einer Konfiguration macht den Wechsel des LLM-Anbieters billig. Und ein {{< g "adr" >}}ADR{{< /g >}} darf schon nach einem Tag durch einen neuen abgelöst werden, solange beide mit Begründung stehen bleiben.
