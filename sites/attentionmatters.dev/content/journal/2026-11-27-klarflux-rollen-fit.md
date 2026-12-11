---
title: "Was mich antreibt, statt einer Liste von Jobtiteln"
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "hypothese", "adr"]
---

Schlüsselwort-Regeln erkennen nur, was man vorher kennt. Neue Rollen wie
„Forward Deployed Engineer“ tauchen schneller auf, als ich eine Liste pflegen kann.
Und eine Liste sagt nicht, warum eine Rolle passt. Seit heute bewertet deshalb ein
Sprachmodell jede neue Stelle, zunächst im Schattenmodus: Es urteilt, aber es
sortiert noch nichts aus.

## Antriebe statt Lebenslauf

Ein Lebenslauf zeigt, was jemand getan hat. Er zeigt nicht, was ihn antreibt. Genau
das soll klarflux nutzen
([ADR-0020](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0020-role-fit-from-drivers.md)):
In einem Karriere-Interview mit Claude habe ich vier Antriebe beschrieben. Was will
ich mit meiner Arbeit erreichen? Was macht mir Freude? Wo war ich wirksam, und unter
welchen Bedingungen? Wie will ich mich entwickeln? Daraus entsteht ein Rollenprofil in
Klartext.

Pro Stelle fragt das Modell nur: Passt die Rolle grob zum Profil? Die Antwort ist
*passt*, *passt nicht* oder *unsicher*, mit einem Satz Begründung. Rollen, die ich
nicht kenne, die aber zu meinen Antrieben passen könnten, markiert es als *neu für
dich*.

## Das ist eine Hypothese

Ob das funktioniert, weiß ich nicht. Deshalb steht der Ansatz als Hypothese H1 im
[Register](https://github.com/kemperfekt/klarflux/blob/main/docs/hypotheses.md), mit
Signalen dafür und dagegen und einem Termin, an dem ich prüfe. Der Schattenmodus
liefert die Daten: Ich vergleiche meine eigenen Urteile mit denen des Modells.

## Was nicht glatt lief

Geplant war Claude Haiku über Vertex AI in der EU, mit der Google-Anmeldung, die schon
existierte. Jeder Aufruf scheiterte mit `429 RESOURCE_EXHAUSTED`: Ein neues
Google-Cloud-Projekt bekommt keine Quote für Partnermodelle, und mein Antrag wurde
abgelehnt. Einen Tag später lief es direkt über die Anthropic-API, mit Prepaid-Guthaben
und Ausgabenlimit
([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)).

## Was ich daraus mitnehme

Eine Architekturentscheidung ist erst entschieden, wenn der erste echte Aufruf
durchgeht. Die Wahl des Anbieters ist deshalb Konfiguration, nicht Code.
