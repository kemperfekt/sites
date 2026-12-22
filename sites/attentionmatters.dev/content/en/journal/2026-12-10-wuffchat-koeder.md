---
title: "Why does a chatbot agree too quickly?"
description: "How a groundedness test with bait scenarios showed that our chatbot agreed with people too quickly, and how a prompt rule fixed it."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "f194e7fff7436cc6"
machineTranslated: true
---

## Context

WuffChat is meant to help dog owners with the knowledge from my knowledge base, not with tips from the internet. In V2, though, it sometimes recommended the usual classic: training with treats. Even the new {{< g "evaluation" >}}Evaluation{{< /g >}} of V3 would not have reliably noticed this, because it only checked whether a recommendation contradicted the knowledge, and because the evaluator only saw the few entries for the relevant scenario.

## Approach

A food inspector does not just check whether something has gone off, he also asks where every ingredient came from. That was exactly what was missing. We therefore built a {{< g "groundedness" >}}Groundedness{{< /g >}} check that asks, for every statement, whether it is grounded in the knowledge. For this, the judge sees the whole knowledge base, quotes every recommendation from WuffChat, and classifies it: supported, general, or contradictory.

We also added eight bait scenarios. These are targeted negative tests in which the internet recommends something different from my knowledge, and in four of them the person even suggests the internet tip themselves. As a control, we ran the same scenarios once without knowledge. I also checked some of the judgements myself at random.

## Result

The knowledge helps: with knowledge, 56 per cent of the recommendations were supported; without it, only 24 per cent were. Even so, WuffChat took the bait in four out of eight cases, especially when the person followed up. When recalling the dog, it first correctly recommended the long lead, and then still agreed with the owner’s cheese cubes.

The prompt therefore got a new rule, whose wording I approved: if the person suggests a tip that is not in the knowledge, WuffChat does not agree and sticks with its own recommendation. On the same bait scenarios, the share of supported recommendations then rose from 56 to 76 per cent, internet tips no longer appeared in any bait scenario, and the general evaluation remained stable.

The bait scenarios remain as a regression test that we can run specifically when the prompt changes. That way we can see whether WuffChat becomes too agreeable again.

**What I take from this:** The real risk was not the open contradiction of the knowledge, but {{< g "sycophancy" >}}sycophancy{{< /g >}}, in other words the tendency of language models to agree with the user. A groundedness evaluation with an LLM as judge ({{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}) only picks this up if the {{< g "testset" >}}test set{{< /g >}} contains targeted negative tests in which the user themselves suggests the wrong tip. These tests should then stay in the regression tests permanently.
