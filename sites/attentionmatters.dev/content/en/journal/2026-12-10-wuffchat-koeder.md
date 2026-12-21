---
title: "Why does a chatbot agree too quickly?"
description: "How a groundedness test with bait scenarios showed that our chatbot agrees with the user too quickly, and how a prompt rule fixed it."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "98aecb581086ca2b"
machineTranslated: true
---

## Context

WuffChat is meant to help dog owners using the knowledge from my knowledge base, not tips from the internet. In V2, it still sometimes recommended the old classic: training with treats. Our evaluation did not reliably catch this, because it only checked whether a recommendation contradicted the knowledge, and because the evaluator only saw the two or three entries relevant to the scenario.

## Approach

A food inspector does not just check whether something has gone off, they also ask where each ingredient came from. That was exactly what was missing. So we built a groundedness check that asks, for every statement, whether it is grounded in the knowledge. For this, the reviewer sees the whole knowledge base, quotes every recommendation from WuffChat and classifies it: supported, general or contradictory.

We also added eight bait scenarios. These are targeted negative tests in which the internet recommends something different from my knowledge, and in four of them the human even suggests the internet tip themselves. As a countercheck, the same conversations also ran once without knowledge. I checked part of the judgments myself at random.

## Result

The knowledge makes a difference: with knowledge, 56 per cent of the recommendations were supported, without it only 24 per cent. Even so, WuffChat bit on four out of eight baits, especially when the human pressed further. In the recall case, it first correctly recommended the long lead, and then still agreed with the owner’s cheese cubes.

The prompt therefore got a new rule, which I approved word for word: if the human suggests a tip that is not in the knowledge, WuffChat does not agree and sticks to its own recommendation. On the same baits, the share of supported recommendations then rose from 56 to 76 per cent, internet tips no longer appeared in any bait, and the general evaluation remained stable.

The bait scenarios remain as regression tests, so we notice immediately if a later change to the prompt makes WuffChat too compliant again.

There is one place where the food inspector analogy falls short: an ingredient without proof of origin is not automatically bad, and with WuffChat, too, a general piece of advice is not wrong. It only becomes risky when it contradicts my knowledge and WuffChat agrees anyway.

**What I take from this:** The real risk was not open contradiction of the knowledge, but sycophancy, that is, language models’ tendency to agree with the user. A groundedness evaluation with an LLM as the reviewer (LLM-as-a-Judge) only detects this if the test set contains targeted negative tests in which the user themselves suggests the wrong tip. These tests should then stay in the regression tests permanently.
