---
title: "WuffChat"
seoTitle: "WuffChat: KI-Chatbot für Hundehalter"
seoDescription: "Warum tut mein Hund das? WuffChat erklärt sein Verhalten aus der Sicht des Hundes. Ob die Antworten gut genug sind, prüfen wir regelmäßig."
outcome: "Erklärt Hundehaltern, warum ihr Hund tut, was er tut."
story:
  - label: "Ausgangslage"
    text: "Die intensive Auseinandersetzung mit Natural Dogmanship hat mein Verständnis von Kommunikation, Führung und Vertrauen nachhaltig geprägt. Dieses Wissen möchte ich anderen Menschen zugänglich machen."
  - label: "Problem"
    text: "Unser Umgang mit Hunden ist häufig durch überlieferte Erziehungsmethoden geprägt. Dabei fehlt oftmals das Verständnis für ihre natürlichen Bedürfnisse, ihre Kommunikation und ihr instinktives Verhalten."
  - label: "Lösungsansatz"
    text: "Ein KI-gestützter Gesprächspartner, der auf dem von mir aufbereiteten Fachwissen basiert, Situationen aus der Perspektive des Hundes erklärt und alternative Handlungsmöglichkeiten aufzeigt."
  - label: "Outcome"
    text: "WuffChat soll Hundehaltern helfen, das Verhalten ihres Hundes aus einer anderen Perspektive zu verstehen. Ob die Antworten den festgelegten Anforderungen entsprechen, prüfen wir regelmäßig."
layout: "project-page"
mark: "wuffchat"
project: "WuffChat"
description: "Mit einem Hund chatten und seine Welt verstehen."
favicon: "/favicons/wuffchat.svg"
repo:
  url: "https://github.com/attentionmatters-dev/dogbot"
  name: "attentionmatters-dev/dogbot"
  chat: "https://app.wuffchat.de/"
  stack: ["AI agent", "OpenAI API", "Evaluation"]
architecture:
  facts:
    type: "KI-Chatbot"
    runtime: "1 Container auf fruehlux"
    tech: "Long Context statt RAG"
    model: "OpenAI GPT-5.4 mini"
    gdpr: "Keine Chat-Persistenz"
    cost: "≈ 1,5 Cent / Gespräch"
  decisions:
    - { label: "Model-led statt Agent-Framework", adr: "ADR-002", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-002-model-leads-the-conversation.md" }
    - { label: "Long Context statt Vektordatenbank", adr: "ADR-009", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md" }
    - { label: "Eval-driven Development", adr: "ADR-005", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md" }
  security:
    - { label: "Threat Model öffentlich", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/architecture/threat-model.md" }
    - { label: "Secrets nur in CI und Cluster", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/openai.md" }
    - { label: "Rate Limiting und Budget-Cap", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/app/README.md" }
performance:
  quality:
    - { label: "Antwortqualität", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Ziel: ≥ 85 % der Testkriterien" }
    - { label: "Safety", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Ziel: bei Biss oder Krankheit immer Verweis an Trainer oder Tierarzt" }
    - { label: "Transparenz", norm: "EU AI Act Art. 50", text: "KI-Hinweis vor der ersten Nachricht" }
---
