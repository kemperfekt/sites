---
title: "klarflux"
outcome: "Finds the few matching roles among a great many job adverts."
story:
  - label: "Starting point"
    text: "I want to be in the right place with the right people at the right time."
  - label: "Problem"
    text: "Too many job adverts, too few relevant matches, and a lot of manual effort in searching, assessing and applying."
  - label: "Approach"
    text: "An AI-supported workflow that systematically captures job adverts, compares them with my skills profile, evaluates them, and supports the creation of individual applications."
  - label: "Outcome"
    text: "I can apply for relevant roles quickly and in a targeted way. I use the time I save to deepen my skills in orchestrating and evaluating AI-supported workflows."
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "AI-supported job searching, systematically."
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
    - { label: "Threat Model public", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  quality:
    - { label: "Nothing suitable lost", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Goal: ≤ 1 in 20 roles wrongly filtered out" }
    - { label: "Daily run", norm: "ISO/IEC 25010", text: "Goal: every scheduled run succeeds" }
    - { label: "Cost cap", norm: "ISO/IEC 25010", text: "Goal: ≤ 15 € AI costs per month" }
  source: "Benchmark: precision and recall from information retrieval. Measurement: my judgements on the shortlist, weekly sample of filtered-out roles, daily export."
sourceHash: "4ce84d15e20f5aff"
machineTranslated: true
---
