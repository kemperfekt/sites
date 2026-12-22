---
title: "klarflux"
outcome: "AI-assisted job searching with a system."
story:
  - label: "Situation"
    text: "I want to be in the right place with the right people at the right time."
  - label: "Problem"
    text: "Too many job adverts, too few relevant matches, and a lot of manual effort in searching, assessing, and applying."
  - label: "Approach"
    text: "An AI-assisted workflow that systematically collects job adverts, matches them against my skills profile, evaluates them, and supports the creation of tailored applications."
  - label: "Outcome"
    text: "I can apply quickly and in a targeted way for relevant roles. I use the time I save to deepen my skills in orchestrating and evaluating AI-assisted workflows."
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "AI-assisted job searching with a system."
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
    - { label: "Public threat model", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  quality:
    - { label: "No suitable matches lost", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Goal: ≤ 1 in 20 jobs wrongly filtered out" }
    - { label: "Daily run", norm: "ISO/IEC 25010", text: "Goal: every scheduled run succeeds" }
    - { label: "Cost cap", norm: "ISO/IEC 25010", text: "Goal: ≤ €15 AI costs per month" }
  source: "Benchmark: precision and recall from information retrieval. Measurement: my judgements on the shortlist, weekly sample checks of filtered-out jobs, daily export."
sourceHash: "6870c7186717863a"
machineTranslated: true
---
