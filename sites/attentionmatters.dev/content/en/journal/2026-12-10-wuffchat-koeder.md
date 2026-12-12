---
title: "WuffChat agreed too quickly"
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
sourceHash: "0325bc30fd720bf2"
machineTranslated: true
---

## Context

In V2, WuffChat sometimes gave general tips from the internet, for example
training with treats, instead of the advice from my knowledge base. The evaluation did not
catch this reliably, because it only checks whether a piece of advice contradicts the knowledge, and
because the reviewer only sees the two or three entries that belong to the scenario.

## Approach

So we built our own groundedness check, which asks whether each statement is
anchored in the knowledge. A reviewer sees the whole knowledge base, lists every
piece of advice and every explanation from WuffChat with a quote and classifies them: in the knowledge,
generic, or contradictory. On top of that, there are eight bait scenarios, that is,
targeted negative tests in which the internet gives different advice from my knowledge. In four of them
the human suggests the internet tip themselves. As a countercheck, the same
conversations run once without knowledge. I also checked a sample of the judgements myself.

## Result

The knowledge clearly guides WuffChat: with knowledge, 56 per cent of the advice was in
the knowledge base; without it, only 24 per cent. But in four out of eight baits, an
internet tip still came through, especially when the human followed up. In the recall example,
WuffChat first correctly recommended a long lead and then agreed with the owner’s cheese cubes.

After that, the prompt got a new rule, whose wording I approved:
If the human suggests a tip that is not in the knowledge, WuffChat does not agree and
sticks to its own advice. On the same baits, the share of supported advice then rose from 56 to 76 per cent, and no
internet advice appeared in any bait. The general evaluation stayed stable.

The first run cost $2.04, because with newer models OpenAI does not charge the fixed instruction part at the cheaper cache price. Since the knowledge has been the first message in the conversation, a run now costs only about a third of that. The baits remain as a regression test, so that WuffChat stays close to its knowledge after the next change to the prompt.
