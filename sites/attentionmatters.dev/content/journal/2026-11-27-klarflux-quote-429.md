---
title: "Die Architektur stand, dann kam 429"
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "adr"]
---

Seit heute bewertet in klarflux ein Sprachmodell jede neue Stelle und schätzt ein, ob
die Rolle grob zu dem passt, was mich antreibt. Geplant war das allerdings etwas
anders, als es jetzt läuft.

## Der Plan

Die Idee war, Claude Haiku über Vertex AI zu nutzen, also über Googles KI-Plattform
([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)).
Das fand ich elegant, weil die schlüssellose Anmeldung bei Google schon existierte,
die Verarbeitung in der EU geblieben wäre und ich keinen weiteren Anbieter gebraucht
hätte.

## Was dann passiert ist

Jeder Aufruf kam mit `429 RESOURCE_EXHAUSTED` zurück. Das lag aber nicht daran, dass
ich zu viele Anfragen geschickt hätte. Ein neues Google-Cloud-Projekt hat für Modelle
von Partnern wie Anthropic schlicht keine Quote. Ich habe dann eine Quote beantragt,
und Google hat das abgelehnt, weil Projekt und Abrechnungskonto noch zu neu sind.

## Der Ausweg

Am selben Tag haben wir dann auf die Anthropic-API umgestellt, mit Prepaid-Guthaben und
einem Ausgabenlimit in der Konsole als harte Grenze
([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)).
Dafür gibt es jetzt doch einen API-Schlüssel als Secret, und die Verarbeitung findet
nicht mehr zwingend in der EU statt. Für meine persönliche Nutzung finde ich das
vertretbar. Die Änderungen in Google Cloud haben wir wieder zurückgebaut, damit dort
keine Berechtigungen liegen bleiben, die niemand mehr braucht. Welcher Anbieter genutzt
wird, ist seitdem eine Einstellung und kein Code mehr, und der Adapter für Vertex AI
bleibt drin, falls die Quote irgendwann doch kommt.

## Was ich daraus mitnehme

Eine Architekturentscheidung ist für mich erst wirklich entschieden, wenn der erste
echte Aufruf funktioniert. Und es ist völlig in Ordnung, eine ADR schon nach einem Tag
durch eine neue abzulösen, solange beide mit ihrer Begründung dastehen.
