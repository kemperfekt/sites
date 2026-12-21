---
title: "WuffChat is public"
description: "What is live in the first release candidate of WuffChat, where the evaluation stands, and which edge case is still open."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
sourceHash: "7b3a5e46c420c9bb"
machineTranslated: true
---

## Context

Since 11 December, anyone can talk to WuffChat on [app.wuffchat.de](https://app.wuffchat.de), without signing in and on my own fruehlux cluster. That makes WuffChat V3 a release candidate, something like a dress rehearsal: the play is set, there is an audience, and from now on it is about quality and operations.

A person describes in the chat what their dog is doing, and WuffChat explains it from the dog’s point of view through four instincts: hunting, territory, pack, and sexuality. The model leads the conversation, not the code, and all the knowledge of around 55,000 tokens is in the context, without a vector database.

## Approach

At first, I wanted to put the chat behind a login. I decided against it because curious people should be able to try WuffChat straight away. Because every answer calls a language model, the application has protected itself since then: two trial conversations per visitor, limits per minute and hour, a check on origin, and a fixed daily budget. The last line of defence is the limit in the OpenAI project. A response takes 2.4 seconds at the median.

Measurement continues with the test set of 21 scenarios and 163 criteria, as described in the [post about the test set](/de/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new first-aid texts, we had to adjust one scenario, because it still expected the old advice about staying alone and counted the correct answer as an error.

## Result

The latest full run is at 86.8 percent across two runs; the target is 85 percent. Even so, the result is not completely clean: in the vet emergency case, WuffChat did not address the person with “du” in one run. The advice itself was correct, namely to go to the vet immediately, but the edge cases should pass without exception. I did not want a separate prompt rule just for this detail. That is the most important open point on the way to release.

Deployment also had one hiccup. After a planned rebuild of the cluster, the application key was still encrypted for the old cluster, and for about half an hour WuffChat and all the pages were unreachable. I noticed it in the browser, not through an alert. Next up are a stable fruehlux with alerting, the recurring weaknesses in the test set, and a comparison of two to three OpenAI models.

One part of the dress rehearsal picture does not quite fit: after a dress rehearsal comes the premiere, and the play stays the same. WuffChat, by contrast, keeps changing, and every change has to go back through the test set.

**What I take from this:** The step to a public release candidate was small, because the evaluation, rate limiting, and GitOps deployment were already in place. The decision against login was the real work, because it requires an application that limits its own costs. What is missing now cannot be measured without real users: how people who are not me talk to WuffChat.
