---
title: "klarflux"
seoTitle: "klarflux: job search with AI"
seoDescription: "klarflux finds the few matching roles among a great many job adverts. The AI compares them with my skills profile, the decision is mine."
outcome: "Finds the few matching roles among a great many job adverts."
story:
  - label: "Starting point"
    text: "I want to be in the right place with the right people at the right time."
  - label: "Problem"
    text: "Too many job adverts, too few relevant matches, and a lot of manual effort in searching, assessing and applying."
  - label: "Approach"
    text: "An AI-supported workflow that systematically captures job adverts, compares them with my skills profile, evaluates them, and supports the creation of individual applications."
  - label: "Outcome"
    text: "klarflux helps me to recognise suitable roles and prepare applications. I am still determining the actual time saved."
example:
  id: "shadow-mode"
  title: "Example: when the filter was allowed to exclude jobs"
  text:
    - "klarflux compares what a job advert strictly requires with my exclusion criteria, such as the share of travel. At first, this filter only ran in shadow mode: it recorded which jobs it would exclude and why. It didn’t change my shortlist."
    - "We then compared its decisions with the ones I had already made. Some of the jobs I had rejected would have been excluded by the filter too. Whether to switch it on depended on the opposite question, though: would it also have excluded a job I had kept?"
    - "In two test runs there wasn’t a single one, and only then did I switch it on. Two test runs don’t guarantee anything, though, so the excluded jobs are kept in a separate list with the reason for each one. That way, I can still check later whether I’ve missed a suitable job. The filter never excludes anything I explicitly want to keep."
  links:
    - { label: "Decision about the filter", adr: "ADR-0032", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0032-must-have-check-against-approved-no-gos.md" }
    - { label: "Change after the test runs", url: "https://github.com/attentionmatters-dev/klarflux/pull/258" }
layout: "project-page"
mark: "klarflux"
project: "klarflux"
description: "AI-supported job searching, systematically."
favicon: "/favicons/klarflux.svg"
repo:
  url: "https://github.com/attentionmatters-dev/klarflux"
  name: "attentionmatters-dev/klarflux"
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
    - { label: "Google Sheets as UI", adr: "ADR-0002", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0002-google-sheets-as-user-interface.md" }
    - { label: "Deterministic pipeline, AI only for judgements", adr: "ADR-0004", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md" }
    - { label: "Human-in-the-Loop", adr: "ADR-0008", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md" }
  security:
    - { label: "Threat Model public", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/threat-model.md" }
    - { label: "Keyless Auth (WIF)", adr: "ADR-0017", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0017-access-to-job-alerts-and-google-storage.md" }
    - { label: "Privacy by Design", adr: "ADR-0011", url: "https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md" }
performance:
  quality:
    - { label: "Nothing suitable lost", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Goal: ≤ 1 in 20 roles wrongly filtered out" }
    - { label: "Daily run", norm: "ISO/IEC 25010", text: "Goal: every scheduled run succeeds" }
    - { label: "Cost cap", norm: "ISO/IEC 25010", text: "Goal: ≤ 15 € AI costs per month" }
  source: "Benchmark: precision and recall from information retrieval. Measurement: my judgements on the shortlist, weekly sample of filtered-out roles, daily export."
sourceHash: "12033d6ea8aae829"
machineTranslated: true
---
