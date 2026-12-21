---
title: "Why does a chatbot agree too quickly?"
description: "How a groundedness test with bait scenarios showed that our chatbot was agreeing with people too quickly, and how a prompt rule fixed it."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "9bc350ed8d24dcc5"
machineTranslated: true
---

## Context

WuffChat is meant to help dog owners with the knowledge from my own knowledge base, not with tips from the internet. In V2, though, it sometimes still recommended the classic approach of training with treats. Our {{< g "evaluation" >}}evaluation{{< /g >}} did not spot this reliably, because it only checked whether a recommendation contradicted the knowledge, and because the evaluator only saw the two or three entries for the relevant scenario.

## Approach

A food inspector does not just check whether something has gone off, they also ask where each ingredient came from. That was exactly what was missing. We therefore built a {{< g "groundedness" >}}groundedness{{< /g >}} check that asks, for every statement, whether it is grounded in the knowledge. To do that, the reviewer sees the whole knowledge base, quotes every recommendation from WuffChat, and classifies it: supported, general, or in conflict.

We also added eight bait scenarios. These are targeted negative tests in which the internet recommends something different from my knowledge, and in four of them the person even suggests the internet tip themselves. As a countercheck, the same conversations also ran once without knowledge. I checked a sample of the judgements myself.

## Result

The knowledge makes a difference: with knowledge, 56 per cent of the recommendations were supported; without it, only 24 per cent were. Even so, WuffChat took the bait in four out of eight cases, especially when the person followed up. On recall, it first correctly recommended the long lead, and then still agreed to the owner's cheese cubes.

The prompt therefore got a new rule, the wording of which I approved: if the person suggests a tip that is not in the knowledge, WuffChat does not agree and sticks to its recommendation. On the same bait scenarios, the share of supported recommendations then rose from 56 to 76 per cent, internet tips no longer appeared in any bait scenario, and the general evaluation remained stable.

The bait scenarios remain as a regression test so that we notice straight away if a later change to the prompt makes WuffChat too agreeable again.

There is one place where the food inspector analogy falls short: an ingredient without proof of origin is not automatically bad, and a general piece of advice is not wrong for WuffChat either. It only becomes dangerous when it contradicts my knowledge and WuffChat still agrees.

**What I take from this:** The real risk was not an open contradiction with the knowledge, but {{< g "sycophancy" >}}sycophancy{{< /g >}}, that is, the tendency of language models to agree with the user. A groundedness evaluation with an LLM as the reviewer ({{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}) only catches this if the {{< g "testset" >}}test set{{< /g >}} contains targeted negative tests in which the user themselves suggests the wrong tip. These tests then belong permanently in the regression tests.
