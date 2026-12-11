---
title: "WuffChat speaks freely now, and I can measure it"
date: 2026-12-09
draft: false
projects: ["WuffChat"]
tags: ["dogbot", "fruehlux", "ki", "openai", "evaluation"]
sourceHash: "a3d9d7eda8097ca7"
machineTranslated: true
---

DogBot is a separate project and will be the first application on fruehlux. I have been rebuilding it since November, and since today I know how good it is: with the new system prompt, WuffChat meets 83 instead of 53% of the criteria in my test set.

## Why I ended V2

In WuffChat, the dog explains its behaviour itself, from its own point of view and through four instincts: hunting, territory, pack and sexuality. The knowledge behind it comes from the training materials of a certified dog training specialist.

V2 ran online in 2025, but the conversation followed a state machine, meaning fixed steps in the code. If an answer did not fit the expected step, the bot went round in circles. A first attempt at self-built agent logic kept asking for things it already knew. And I never measured whether a change made the answers better, only judged by feeling. I therefore ended V2 with a balance sheet and started again in the [public repository](https://github.com/kemperfekt/dogbot).

## Three decisions for V3

The model leads the conversation. The code only sets hard limits such as input length and topic area, because fixed rules for the flow of conversation were the source of the errors in V2.

All the knowledge fits into the context, that is, into the instructions the model reads with every answer. A vector database that fetches suitable text passages is no longer needed. A short comparison with targeted lookup produced the same quality with faster responses and similar costs.

The test set is the benchmark: 20 scenarios in which a simulated dog owner talks to WuffChat and a second model assesses each criterion. The target is at least 85%, and edge cases such as an emergency for the vet must always pass.

## What did not go smoothly

The evaluator judged too strictly. It already counted short turns such as “If you like” as repetition. I assessed five conversations myself, tightened the criterion accordingly, and the share rose to 93%. With two runs combined, it is around 85%, so the measurement varies noticeably, and individual edge cases still fail because of specialist terms.

My output limit at OpenAI also stopped the measurements, right in the middle of work on the next prompt. Every run costs money, especially the evaluator. I now measure first with a few scenarios and only at the end with the full set.

## What I take from this

What I have built so far is the knowledge base, system prompt and measurement. WuffChat only speaks in evaluation, not yet with people: the agent core, chat interface and deployment on fruehlux are planned, not implemented. Measure first, then build feels slower, but every decision now has a number. Next I am building the agent core that brings WuffChat out of evaluation and into a real conversation.
