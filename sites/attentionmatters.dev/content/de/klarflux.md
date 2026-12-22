---
title: "klarflux"
outcome: "Findet unter sehr vielen Stellenanzeigen die wenigen, die passen."
story:
  - label: "Ausgangslage"
    text: "Ich will zur richtigen Zeit mit den richtigen Leuten am richtigen Ort sein."
  - label: "Problem"
    text: "Zu viele Stellenangebote, zu wenig relevante Treffer und ein hoher manueller Aufwand bei der Suche, Bewertung und Bewerbung."
  - label: "Lösungsansatz"
    text: "Ein KI-gestützter Workflow, der Stellenangebote systematisch erfasst, mit meinem Kompetenzprofil abgleicht, bewertet und die Erstellung individueller Bewerbungen unterstützt."
  - label: "Outcome"
    text: "Ich kann mich gezielt und schnell auf relevante Stellen bewerben. Die gewonnene Zeit nutze ich, um meine Kompetenzen in der Orchestrierung und Evaluation KI-gestützter Workflows zu vertiefen."
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "KI-gestützte Jobsuche mit System."
favicon: "/favicons/klarflux.svg"
repo:
  url: "https://github.com/kemperfekt/klarflux"
  name: "kemperfekt/klarflux"
  stack: ["LLM engineering", "Evaluation", "Python"]
architecture:
  facts:
    type: "KI-Automatisierung"
    runtime: "GitHub Actions"
    tech: "Python · Google Workspace APIs"
    model: "Claude Haiku 5.5"
    gdpr: "PII nur bei Bewerbung"
    cost: "… € / Bewerbung"
  decisions:
    - { label: "Google Sheets als UI", adr: "ADR-0002", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministische Pipeline, KI nur für Urteile", adr: "ADR-0004", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat Model öffentlich", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  quality:
    - { label: "Nichts Passendes verloren", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Ziel: ≤ 1 von 20 Stellen fälschlich aussortiert" }
    - { label: "Täglicher Lauf", norm: "ISO/IEC 25010", text: "Ziel: jeder geplante Lauf erfolgreich" }
    - { label: "Kostendeckel", norm: "ISO/IEC 25010", text: "Ziel: ≤ 15 € KI-Kosten im Monat" }
  source: "Benchmark: Precision und Recall aus dem Information Retrieval. Messung: meine Urteile zur Shortlist, wöchentliche Stichprobe der aussortierten Stellen, täglicher Export."
---
