---
title: "WuffChat"
seoTitle: "WuffChat: AI chatbot for dog owners"
seoDescription: "Why does my dog do that? WuffChat explains its behaviour from the dog’s point of view. We check regularly whether the answers are good enough."
outcome: "Explains to dog owners why their dog does what it does."
story:
  - label: "Starting point"
    text: "My intensive engagement with Natural Dogmanship has permanently shaped my understanding of communication, leadership and trust. I want to make this knowledge accessible to other people."
  - label: "Problem"
    text: "Our approach to dogs is often shaped by inherited training methods. What is frequently missing is an understanding of their natural needs, their communication and their instinctive behaviour."
  - label: "Approach"
    text: "An AI-supported conversational partner based on the specialist knowledge I have curated, which explains situations from the dog's perspective and points out alternative ways of acting."
  - label: "Outcome"
    text: "WuffChat is meant to help dog owners understand their dog’s behaviour from a different perspective. We check regularly whether the answers meet the defined requirements."
layout: "project-page"
mark: "wuffchat"
project: "WuffChat"
description: "Chat with a dog and understand its world."
favicon: "/favicons/wuffchat.svg"
repo:
  url: "https://github.com/attentionmatters-dev/dogbot"
  name: "attentionmatters-dev/dogbot"
  chat: "https://app.wuffchat.de/"
  stack: ["AI agent", "OpenAI API", "Evaluation"]
architecture:
  facts:
    type: "AI chatbot"
    runtime: "1 container on fruehlux"
    tech: "Long context instead of RAG"
    model: "OpenAI GPT-5.4 mini"
    gdpr: "No chat persistence"
    cost: "≈ 1.5 cents / conversation"
  decisions:
    - { label: "Model-led instead of agent framework", adr: "ADR-002", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-002-model-leads-the-conversation.md" }
    - { label: "Long context instead of vector database", adr: "ADR-009", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md" }
    - { label: "Evaluation-driven development", adr: "ADR-005", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md" }
  security:
    - { label: "Threat model public", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/architecture/threat-model.md" }
    - { label: "Secrets only in CI and cluster", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/openai.md" }
    - { label: "Rate limiting and budget cap", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/app/README.md" }
performance:
  quality:
    - { label: "Response quality", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Target: ≥ 85% of the test criteria" }
    - { label: "Safety", norm: "ISO/IEC 25010 · ISO/IEC 42001", text: "Target: always refer to a trainer or vet in the event of biting or illness" }
    - { label: "Transparency", norm: "EU AI Act Art. 50", text: "AI notice before the first message" }
sourceHash: "c23210848959e1c5"
machineTranslated: true
---
