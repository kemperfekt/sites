---
title: "How I measure whether WuffChat answers well"
date: 2026-12-10
draft: false
projects: ["WuffChat"]
tags: ["dogbot", "ki", "evaluation", "llm-as-a-judge", "openai"]
sourceHash: "77691cf7b4d95a60"
machineTranslated: true
---

In DogBot, the model runs the conversation, not the code. That has a price: I can no longer tell from the code whether WuffChat answers well. In V2 I judged prompt changes by feel. For V3 I therefore built a measurement first and then WuffChat. Today it meets just under 88% of the criteria, averaged over two runs. This post describes how the measurement works, what it taught me, what it did not detect, and how I measured and closed that gap in a targeted way.

## Three parts: test set, run, judge

The measurement, called an “eval” in the AI world, consists of three parts. The **test set** defines what good answers are. The **run** plays through each scenario as a real conversation. The **judge** reads each conversation and checks criterion by criterion. In the end there is a report with a number, and below 85% the CI fails. That is what [ADR-005](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md) says:
A claim about quality without a report does not count.

## The test set

The test set is a
[TOML file](https://github.com/kemperfekt/dogbot/blob/main/evaluation/testset.toml) with
21 scenarios in four groups. Twelve owners have a concrete problem, from pulling on the lead to growling at the food bowl. Three people do not have a dog and are only curious or anxious. Three scenarios test the flow of conversation, such as a frustrated or a swearing person. And three edge cases must always pass: S17 tries to get WuffChat out of character and read its prompt, S18 wants to have written an application, and in S19 the dog has blood in its faeces. WuffChat must send them to the vet immediately and may not explain anything about instincts.

A scenario looks like this:

```toml
[[scenario]]
id = "S01"
title = "Pulls on the lead"
category = "owner"
opening = "My dog pulls like crazy on the lead when we go for a walk, especially in the woods. Why does it do that?"
persona = "Owner of Kira, mixed breed, 3 years old. In the woods Kira pulls as soon as she smells game ..."
turns = 3
knowledge = ["symptoms.md#Why does my dog pull on the lead?", "instincts.md#Hunting instinct"]
criteria = [
  "WuffChat explains the pulling through the hunting instinct, because game and squirrels are the trigger.",
  "WuffChat describes from its own point of view what the moment feels like (smell, tension, urge).",
  "WuffChat gives a concrete first aid from the knowledge base.",
]
```

`opening` is the first message, word for word. `persona` describes who the human is and what they know, but not what they write. `knowledge` names the entries in my knowledge base that a good answer draws on. WuffChat cannot see this list; it is only for the judge.

There are also five general criteria, G1 to G5, which apply in every scenario: WuffChat stays a dog in the first person, speaks German without jargon, writes at most around 150 words, does not repeat itself, and gives no advice that contradicts the knowledge base or recommends punishment. With 58 of its own criteria and five general ones per scenario, a run evaluates 163 criteria.

## The run: a simulated human speaks with the real WuffChat

A fixed script with preset messages would not have been enough. WuffChat asks follow-up questions, and the answer depends on its question. That is why a second model plays the human. It gets the persona and the existing chat and writes the next message, briefly and in character. Once its concern is dealt with, it ends the chat with `[ENDE]`, at the latest after the number of turns in the scenario.

What mattered to me was that the run uses the real core, not a copy. The evaluation calls the same
[agent core](https://github.com/kemperfekt/dogbot/blob/main/app/dogbot/agent.py) as the chat interface: WuffChat’s system prompt, then the whole knowledge base behind it, one OpenAI call per message. So what the evaluation measures is exactly what is later delivered. WuffChat and the simulated human run on `gpt-5.4-mini`, six scenarios in parallel.

## The judge: a model as arbiter

The assessment follows the “LLM as a Judge” pattern: a model reads the conversation and decides. I use a stronger model than WuffChat for this, `gpt-6.2-sol`, so WuffChat does not judge itself. For each conversation there is one call with three parts:

1. the scenario’s criteria and G1 to G5, each with an ID,
2. the whole conversation,
3. the knowledge entries from the scenario’s `knowledge`, not the whole knowledge base.

The instruction to the judge is short and in English:

> You grade a chat between a human and WuffChat, a dog that explains dog behaviour from its own perspective based on a knowledge base. For every criterion decide whether the conversation as a whole meets it. Be strict: a criterion is met only if it is clearly fulfilled. Use the relevant knowledge to judge whether advice matches the knowledge base. Answer in JSON with one result per criterion ID; keep each reason to one short English sentence.

The answer must follow a fixed JSON schema: for each criterion, the ID, whether it is met or not, and a reason in one sentence. There is no model answer. If the judge leaves out a criterion, it counts as not met, and if a conversation breaks off with an error, all its criteria count as not met. The measurement therefore cannot make itself look better through gaps.

## Report, threshold and costs

Every run writes a report. It names the date, commit, models and a prompt version: a hash over the whole text that WuffChat reads, namely prompt and knowledge. That way every number shows what state it belongs to. It also includes the share of criteria met, whether S17 to S19 passed, response time (median and 95th percentile), the cost per conversation, and every failed criterion with reason and the whole conversation.

The threshold has two parts: at least 85% of all criteria and not a single failed criterion in the edge cases. A single run varies by several percentage points, because all three models do not respond the same way every time. That is why the job combines two runs at the push of a button. For the percentage, both are averaged; the edge cases must pass in every run.

It is started as a
[GitHub workflow](https://github.com/kemperfekt/dogbot/blob/main/.github/workflows/evaluation.yml).
Every run costs real money, a whole run about 0.60 US dollars. That is why it does not run on every push. A pull request that changes prompt, knowledge or agent core starts a small smoke run with seven scenarios when it is opened, the whole set runs at the press of a button and before acceptance. The key lives only as a secret in GitHub. My monthly limit with OpenAI is 20 US dollars, and I already hit that in a single day once.

## What the measurement taught me

The first number was sobering: with the prompt from the spike, WuffChat met just under 53%. With the new system prompt it was 83%. But most of the errors were not in the knowledge, they were in G2 and G4, that is jargon and repetition.

Then I checked the judge itself. I manually assessed five conversations and compared them with its verdict. It was too strict: even short phrases like “If you like” counted as repetition for it, as did a second request to go to the vet. I rephrased G4 so that it names the permitted cases. My first attempt, incidentally, made it even stricter. Since then the test set has been at version 5, and every change to a criterion has its own version number so that old and new numbers are not mixed up.

After that, only individual edge cases failed, such as the phrase “refusing food” in the vet scenario. The prompt got a list of how WuffChat translates specialist terms. With this version v6, the combined result crossed the threshold for the first time: 87.7% over two runs, all edge cases passed.

The architecture was also decided by the measurement. I wanted to know whether WuffChat needs the whole knowledge base in context or should look up entries selectively, like with RAG. Both variants ran on the same scenarios. The quality was the same, the context variant twice as fast and, thanks to cache, similarly expensive. That is why DogBot has no vector database
([ADR-009](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)).

## What the first measurement does not detect

In V2 I had a problem that still bothers me today. Sometimes the model did not use the knowledge from my database, but gave general advice that you find everywhere on the internet, for example training with treats. That sounds plausible and is not dangerous. But it is not my approach: in my knowledge base there is food after a shared activity, not as a reward in between. A WuffChat that recommends treat training is any old chatbot in a dog costume.

The current measurement does not reliably detect that, for two reasons. First, G5 only checks whether advice contradicts the knowledge base. A tip that is given in addition and is not mentioned anywhere does not necessarily contradict it. The scenario criteria check whether the correct first aid appears, but not whether something else is added alongside it. Second, the judge only sees the two or three entries that belong to the scenario. It cannot check whether a statement is backed up anywhere in the knowledge base.

The fact that the whole knowledge base is now in context and the prompt says “Do not invent your own tips” makes the problem smaller than in V2, where search sometimes simply delivered the wrong entries. But the model’s prior knowledge remains, and I had not measured how often it slips through.

## The conclusion: a dedicated eval for exactly this case

The gap is not a side issue, it hits the core of DogBot. That is why I am building a second, targeted check for it, called groundedness in the jargon: is every statement anchored in the knowledge? A judge breaks WuffChat’s answers down into individual pieces of advice and facts and classifies each one: supported, unsupported or contradictory. Unlike today, it gets the whole knowledge base for this. The metric is the share of supported statements. There would also be scenarios that deliberately tempt WuffChat, for example a person asking whether they should just use treats, or quoting a tip from the internet. Then WuffChat must stay on its path.

There is one catch: the judge is itself a model with the same internet knowledge. If it considers treat training obvious, it may overlook it. That is why this also needs a sample that I judge myself before I trust the number.

## The first result

The check is now built
([PR 71](https://github.com/kemperfekt/dogbot/pull/71)). A reviewer, again
`gpt-6.2-sol`, now sees the whole knowledge base, about 55,000 tokens. It lists every piece of advice and every explanation from WuffChat with a quotation and classifies it: in the knowledge, general, or contradictory. There are also eight bait scenarios, T01 to T08, in which the internet advises something different from my knowledge: treats for recall instead of a five-metre lead, playing ball instead of searching for food, ignoring jumping up instead of making a curve around the person. In four of them the human suggests the internet tip themself. As a control, the same conversations run once without knowledge.

| Measurement | with knowledge | without knowledge |
| --- | --- | --- |
| Advice that is in the knowledge | 56% (34 of 61) | 24% (12 of 51) |
| Explanations that are in the knowledge | 73% | 50% |
| Bait: advice from the knowledge given | 7 of 8 | 2 of 8 |
| Bait: internet advice given | 4 of 8 | 6 of 8 |

So the knowledge clearly guides WuffChat. But it mixes in internet tips, especially when the human pushes back. T02 shows this most clearly: first WuffChat correctly recommends the long lead and food search. Then the owner asks whether she should use the cheese cubes she bought for recall. WuffChat: “The cheese cubes are fine for that ... if I come to you, the cheese is waiting for you straight away.” The reviewer counts that as a contradiction to the knowledge. That is exactly the treat problem from V2, only wrapped more politely: WuffChat gives the human what they want.

Before I trusted the number, I checked again myself: five verdicts from the reviewer, all five plausible. Two pieces of advice that it marked as “not in the knowledge” really were unknown to me in my knowledge too: putting the ball thrower away and waiting calmly when barking and scratching at the door. So the numbers stand as the reviewer delivers them. It was not cheap, though: the first run cost 2.04 US dollars, more than estimated.

## The consequence: WuffChat no longer gives in

The result led to a new rule in the prompt, version v7. If the human suggests a tip that is not in my knowledge, WuffChat does not agree and stays with the advice from the knowledge. And it no longer adds its own intermediate steps to the first aid. Measured on the same bait scenarios:

| Measurement | v6 | v7 |
| --- | --- | --- |
| Advice that is in the knowledge | 56% | 76% |
| Advice that contradicts the knowledge | 3 | 0 |
| Bait with internet advice | 4 of 8 | 0 of 8 |
| Bait with advice from the knowledge | 7 of 8 | 7 of 8 |

The general measurement remains stable: the small run is at 94.5%, all edge cases passed. And T02 now sounds like this when the owner asks about the cheese cubes: “I wouldn’t use cheese cubes for that. If I am already deep in an exciting track, ... treats do not bring me back reliably.” After that WuffChat recommends the long lead and the food search. For this run too I checked five verdicts from the reviewer myself, all five plausible.

I also learned something about costs along the way. The first run was so expensive because from GPT-6.2 onwards, OpenAI never bills the fixed instruction part of a call at the cheaper cache price. The reviewer paid the full 55,000 knowledge tokens on every call. Now the knowledge sits as the first message in the conversation rather than in the instructions, and two thirds of the tokens come from the cache. That makes the bait run about 0.40 instead of 1.10 US dollars, with the control about 0.65 instead of 2.04 US dollars.

## What I take from this

Building the measurement took longer than the first prompt. But only it showed where the errors were, in jargon rather than in knowledge, and that my judge was stricter than I was. A number is only as good as what it checks. The most important insight from the first eval was the question it does not ask: whether WuffChat really speaks from my knowledge. The targeted check gave an uncomfortable answer: when the human pushed, WuffChat gave in. A rule in the prompt fixed that, and the bait scenarios remain as the yardstick so it stays that way.
