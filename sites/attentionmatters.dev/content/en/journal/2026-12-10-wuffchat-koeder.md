---
title: "WuffChat was too polite"
description: "How a groundedness test with bait scenarios showed that our chatbot agreed with the human too quickly, and how a prompt rule fixed it."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "f0248546358c3427"
machineTranslated: true
---

## Context

WuffChat is meant to help dog owners with the knowledge from my knowledge base, not with tips from the internet. In V2, though, it sometimes still recommended the old classic: training with treats. Our evaluation did not reliably catch this, because it only checked whether a recommendation contradicted the knowledge, and because the evaluator only saw the two or three entries for the relevant scenario.

## Approach

We therefore built a groundedness check that asks, for every statement, whether it is grounded in the knowledge. To do that, the reviewer sees the whole knowledge base, quotes every recommendation from WuffChat, and classifies it: supported, general, or in contradiction.

We also added eight bait scenarios. These are targeted negative tests in which the internet recommends something different from my knowledge, and in four of them the human even suggests the internet tip themselves. As a countercheck, the same conversations also ran once without knowledge. I manually checked a sample of the judgements.

## Result

The knowledge helps: with knowledge, 56 per cent of recommendations were supported, without it only 24 per cent. Even so, WuffChat fell for four out of eight baits, especially when the human followed up. In the recall case, it first correctly recommended the long lead and then still agreed with the owner’s cheese cubes.

The prompt therefore got a new rule, which I approved the wording of: if the human suggests a tip that is not in the knowledge, WuffChat does not agree and sticks to its recommendation. On the same baits, the share of supported recommendations then rose from 56 to 76 per cent, internet tips no longer appeared in any bait, and the general evaluation remained stable.

The baits stay as regression tests so that we notice straight away if a later change to the prompt makes WuffChat pleasing again.

**What I take from this:** The real risk was not an open contradiction of the knowledge, but sycophancy, the tendency of language models to agree with the user. A groundedness evaluation with an LLM as judge (LLM-as-a-Judge) only catches this if the test set contains targeted negative tests in which the user themselves suggests the wrong tip. These tests should then stay permanently in the regression tests.
