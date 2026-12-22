---
title: "klarflux"
outcome: "Finds the few job listings that fit among a great many."
story:
  - label: "Situation"
    text: "I want to be in the right place with the right people at the right time."
  - label: "Problem"
    text: "Too many job adverts, too few relevant matches, and a high manual effort in searching, assessing and applying."
  - label: "Approach"
    text: "An AI-assisted workflow that systematically captures job adverts, matches them against my skills profile, assesses them, and supports the creation of tailored applications."
  - label: "Outcome"
    text: "I can apply quickly and with focus for relevant roles. I use the time I save to deepen my skills in orchestrating and evaluating AI-assisted workflows."
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "AI-assisted job search, structured and systematic."
favicon: "/favicons/klarflux.svg"
repo:
  url: "https://github.com/kemperfekt/klarflux"
  name: "kemperfekt/klarflux"
  stack: ["LLM engineering", "Evaluation", "Python"]
architecture:
  facts:
    type: "AI automation"
    runtime: "GitHub Actions"
    tech: "Python · Google Workspace APIs"
    model: "Claude Haiku 5.5"
    gdpr: "PII only when applying"
    cost: "… € / application"
  decisions:
    - { label: "Google Sheets as UI", adr: "ADR-0002", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministic pipeline, AI only for judgements", adr: "ADR-0004", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat model public", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
sourceHash: "d50cbcb1650a73f9"
machineTranslated: true
---
