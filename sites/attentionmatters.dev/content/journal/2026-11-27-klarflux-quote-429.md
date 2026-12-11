---
title: "Die Architektur stand, dann kam 429"
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "adr"]
---

Seit heute urteilt ein Sprachmodell über jede neue Stelle: Passt die Rolle grob zu
dem, was mich antreibt? Geplant war das anders, als es jetzt läuft.

## Der Plan

Claude Haiku über Vertex AI, Googles KI-Plattform
([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)).
Das klang elegant: Die schlüssellose Anmeldung bei Google gab es schon, die
Verarbeitung bliebe in der EU, und es wäre kein weiterer Anbieter nötig.

## Die Wirklichkeit

Jeder Aufruf kam mit `429 RESOURCE_EXHAUSTED` zurück. Nicht, weil ich zu viel
angefragt hätte. Ein neues Google-Cloud-Projekt hat für Modelle von Partnern wie
Anthropic schlicht keine Quote. Meinen Antrag auf Quote hat Google abgelehnt: Projekt
und Abrechnungskonto seien zu jung.

## Der Ausweg

Am selben Tag lief es direkt über die Anthropic-API, mit Prepaid-Guthaben und einem
Ausgabenlimit in der Konsole als harter Grenze
([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)).
Dafür gibt es jetzt doch einen API-Schlüssel als Secret, und die Verarbeitung findet
nicht mehr zwingend in der EU statt. Für meine persönliche Nutzung ist das vertretbar.
Die Änderungen in Google Cloud habe ich wieder zurückgebaut, damit dort keine
ungenutzte Berechtigung liegen bleibt.

Der Anbieter ist seitdem eine Einstellung, kein Code. Der Adapter für Vertex AI
existiert weiter, falls die Quote eines Tages kommt.

## Was ich daraus mitnehme

Eine Architekturentscheidung ist erst entschieden, wenn der erste echte Aufruf
durchgeht. Eine ADR darf deshalb schon nach einem Tag abgelöst werden. Wichtig ist,
dass beide dastehen, mit dem Grund.
