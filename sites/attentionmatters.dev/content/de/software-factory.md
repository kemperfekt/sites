---
title: "Software Factory"
description: "Wie KI-Agenten und ich Software bauen und betreiben."
layout: "factory"
area: "factory"
slug: "software-factory"
text:
  - "In meiner Software Factory planen, bauen, testen, prüfen und betreiben KI-Agenten Software. Ich führe sie als Product Owner und Architekt und bringe mit, was ich aus Enterprise-Projekten kenne: einen sauberen Entwicklungsprozess (SDLC), Qualitätsziele nach ISO 25010, KI-Management nach ISO/IEC 42001 im Aufbau und regulatorische Anforderungen wie DSGVO und EU AI Act. Claude Code liefert, ChatGPT berät mich strategisch."
  - "Jede Änderung läuft vom Issue über einen Pull Request bis zum Merge, und zwar nur, wenn alle Prüfungen grün sind: Tests, Secret-Scan und bei KI-Anwendungen eine Evaluation der Antwortqualität. Schwer umkehrbare Entscheidungen halten wir als ADR fest."
# Figures: a one-off evaluation of all six repositories over the 30 days up to
# 2026-12-21 (merged pull requests without bots). Benchmarks: DORA, State of
# AI-assisted Software Development 2025, figures 11 to 14. A figure without
# value shows "wird gemessen".
figures:
  - label: "Auslieferungsfrequenz"
    value: "13 / Tag"
    note: "DORA-Spitzengruppe „mehrmals täglich“, dort liegen 16 % der Teams."
  - label: "Durchlaufzeit (Median)"
    value: "12 Min"
    note: "Vom ersten Commit bis zum Merge. Spitzengruppe „unter einer Stunde“ (9 %). Ehrlicherweise: Agenten committen spät, die Arbeit davor zählt nicht mit."
  - label: "Änderungsfehlerrate"
    value: "13 %"
    note: "Gemessen als Anteil der Fix- und Revert-PRs. DORA-Gruppe 8 bis 16 %, die größte."
  - label: "Wiederherstellungszeit"
    note: "Wird noch gemessen."
summary: "Zahlen der letzten 30 Tage, Stand 21.12.2026, im Vergleich mit den DORA-Werten 2025."
source: "Quelle der Vergleichswerte: [DORA, State of AI-assisted Software Development 2025](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf), Abbildungen 11 bis 14."
---
