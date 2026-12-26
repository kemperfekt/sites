---
title: "klarflux"
seoTitle: "klarflux: Jobsuche mit KI"
seoDescription: "klarflux findet unter sehr vielen Stellenanzeigen die wenigen, die passen. Die KI gleicht sie mit meinem Kompetenzprofil ab, die Entscheidung treffe ich."
outcome: "Findet unter sehr vielen Stellenanzeigen die wenigen, die passen."
story:
  - label: "Ausgangslage"
    text: "Ich will zur richtigen Zeit mit den richtigen Leuten am richtigen Ort sein."
  - label: "Problem"
    text: "Zu viele Stellenangebote, zu wenig relevante Treffer und ein hoher manueller Aufwand bei der Suche, Bewertung und Bewerbung."
  - label: "Lösungsansatz"
    text: "Ein KI-gestützter Workflow, der Stellenangebote systematisch erfasst, mit meinem Kompetenzprofil abgleicht, bewertet und die Erstellung individueller Bewerbungen unterstützt."
  - label: "Outcome"
    text: "klarflux unterstützt mich dabei, passende Stellen zu erkennen und Bewerbungen vorzubereiten. Den tatsächlichen Zeitgewinn ermittle ich noch."
example:
  id: "shadow-mode"
  title: "Beispiel: Ab wann der Filter aussortieren durfte"
  text:
    - "klarflux vergleicht, was eine Stellenanzeige zwingend verlangt, mit meinen Ausschlusskriterien, etwa beim Reiseanteil. Anfangs lief dieser Filter nur im Schattenmodus mit: Er hielt fest, welche Stellen er aussortieren würde und warum. An meiner Auswahl änderte er nichts."
    - "Seine Urteile haben wir dann mit meinen früheren Entscheidungen verglichen. Einen Teil der Stellen, die ich abgelehnt hatte, hätte auch der Filter aussortiert. Ob er eingeschaltet wird, hing aber an der anderen Frage: Hätte er auch eine Stelle aussortiert, die ich behalten hatte?"
    - "In zwei Prüfläufen war keine dabei, und erst danach habe ich ihn eingeschaltet. Zwei Prüfläufe garantieren allerdings nichts. Die aussortierten Stellen stehen deshalb mit dem jeweiligen Grund in einer eigenen Liste. So kann ich auch später noch prüfen, ob mir eine passende Stelle entgangen ist. Was ich ausdrücklich behalten will, sortiert der Filter nie aus."
  links:
    - { label: "Entscheidung zum Filter", adr: "ADR-0032", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0032-must-have-check-against-approved-no-gos.md" }
    - { label: "Umstellung nach den Prüfläufen", url: "https://github.com/attentionmatters-dev/klarflux/pull/258" }
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "KI-gestützte Jobsuche mit System."
favicon: "/favicons/klarflux.svg"
repo:
  url: "https://github.com/attentionmatters-dev/klarflux"
  name: "attentionmatters-dev/klarflux"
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
    - { label: "Google Sheets als UI", adr: "ADR-0002", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministische Pipeline, KI nur für Urteile", adr: "ADR-0004", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat Model öffentlich", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  quality:
    - { label: "Nichts Passendes verloren", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Ziel: ≤ 1 von 20 Stellen fälschlich aussortiert" }
    - { label: "Täglicher Lauf", norm: "ISO/IEC 25010", text: "Ziel: jeder geplante Lauf erfolgreich" }
    - { label: "Kostendeckel", norm: "ISO/IEC 25010", text: "Ziel: ≤ 15 € KI-Kosten im Monat" }
  source: "Benchmark: Precision und Recall aus dem Information Retrieval. Messung: meine Urteile zur Shortlist, wöchentliche Stichprobe der aussortierten Stellen, täglicher Export."
---
