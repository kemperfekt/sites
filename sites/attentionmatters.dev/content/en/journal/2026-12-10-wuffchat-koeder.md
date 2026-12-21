---
title: "Why does a chatbot agree too quickly?"
description: "How a groundedness test with bait scenarios showed that our chatbot was too quick to agree with the person, and how a prompt rule fixed it."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "a15800a3a0c40943"
machineTranslated: true
---

## Context

WuffChat is meant to help dog owners with the knowledge from my knowledge base, not with tips from the internet. In V2, though, it still sometimes recommended the classic: training with treats. Our {{< g "evaluation" >}}evaluation{{< /g >}} did not spot this reliably, because it only checked whether a recommendation contradicted the knowledge, and because the evaluator only saw the two or three entries for the relevant scenario.

## Approach

A food inspector does not just check whether something has gone off, they also ask where each ingredient came from. That was exactly what was missing. So we built a {{< g "groundedness" >}}groundedness{{< /g >}} check that asks of every statement whether it is rooted in the knowledge. To do this, the reviewer sees the whole knowledge base, quotes every recommendation from WuffChat and classifies it: supported, general, or in conflict.

We also added eight bait scenarios. These are targeted negative tests in which the internet recommends something different from my knowledge, and in four of them the human even suggests the internet tip themselves. As a counter-check, the same conversations also ran once without knowledge. I checked some of the judgements myself at random.

## Result

The knowledge works: with knowledge, 56 per cent of the recommendations were supported; without it, only 24 per cent were. Even so, WuffChat bit on four of the eight baits, especially when the human pushed back. In the recall example, it first correctly recommended the long lead, then still agreed with the owner’s cheese cubes.

The prompt therefore got a new rule, whose wording I approved: if the human suggests a tip that is not in the knowledge, WuffChat does not agree and sticks with its recommendation. On the same baits, the share of supported recommendations then rose from 56 to 76 per cent, internet tips no longer appeared in any bait, and the general evaluation remained stable.

The baits remain as regression tests, so we will notice straight away if a later change to the prompt makes WuffChat overly agreeable again.

**What I take from this:** The real risk was not the open contradiction of the knowledge, but {{< g "sycophancy" >}}sycophancy{{< /g >}}, that is, the tendency of language models to agree with the user. A groundedness evaluation with an LLM as judge ({{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}) only picks this up if the {{< g "testset" >}}test set{{< /g >}} contains targeted negative tests in which the user themselves suggests the wrong tip. These tests then belong permanently in the regression tests.
