---
title: "Software Factory"
description: "Wie KI-Agenten und ich Software bauen und betreiben."
layout: "factory"
area: "factory"
slug: "software-factory"
text:
  - "In meiner Software Factory baut ein Team aus KI-Agenten Software, und ich führe es als Product Owner und Architekt: Ich setze die Ziele, entscheide und gebe jede wichtige Änderung frei. Claude Code plant, baut, testet und dokumentiert, ChatGPT berät mich bei strategischen Fragen. Alle Projekte folgen denselben Regeln."
  - "Jede Änderung beginnt als Issue und endet als Pull Request, der erst gemergt wird, wenn alle Prüfungen grün sind. Dabei prüft die CI Tests, Commit-Regeln und Secrets, und bei KI-Anwendungen misst eine Evaluation die Antwortqualität, bevor etwas live geht. Schwer umkehrbare Entscheidungen halten wir als ADR fest, damit sie auch Monate später nachvollziehbar sind."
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
