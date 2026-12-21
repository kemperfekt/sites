---
title: "WuffChat is public"
description: "What is live in the first release candidate of WuffChat, where the evaluation stands, and which edge case is still open."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
sourceHash: "639ce0e640c7cc61"
machineTranslated: true
---

## Context

Since 11 December, anyone can talk to WuffChat on [app.wuffchat.de](https://app.wuffchat.de), without signing in and on my own fruehlux cluster. That makes WuffChat V3 a {{< g "release-candidate" >}}release candidate{{< /g >}}, something like a dress rehearsal: the play is in place, the audience is there, and from now on it is about quality and operations.

A person describes in the chat what their dog is doing, and WuffChat explains it from the dog’s point of view through four instincts: hunting, territory, pack and sexuality. The model leads the conversation, not the code, and all the knowledge of around 55,000 tokens is in context, without a vector database.

## Approach

At first I wanted to put the chat behind a login. I decided against that because curious people should simply try WuffChat out. Because every answer calls a language model, the application has since protected itself: two trial conversations per visitor, limits per minute and hour, a provenance check and a fixed daily budget. The last line of defence is the limit in the OpenAI project. An answer takes 2.4 seconds at the median.

Measurement continues on the {{< g "testset" >}}test set{{< /g >}} with 21 scenarios and 163 criteria, as described in the [post about the test set](/de/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new first-aid texts, we had to adjust one scenario, because it still expected the old advice about being left alone and marked the correct answer as an error.

## Result

The last full run is at 86.8 percent across two runs, and the target is 85 percent. It is still not entirely clean: in the vet emergency, WuffChat did not address the human as “du” in one run. The advice itself was correct, namely to go to the vet immediately, but the edge cases should pass without exception. I did not want a separate prompt rule just for that detail. That is the most important open point on the way to the release.

Delivery also had a hiccup. After a planned rebuild of the cluster, the application key was still encrypted for the old cluster, and for about half an hour WuffChat and all pages were unreachable. I noticed it in the browser, not through an alert. Next on the list are therefore a stable fruehlux with alerting, the recurring weaknesses in the test set, and a comparison of two to three OpenAI models.

**What I take from this:** The step to a public release candidate was small, because {{< g "evaluation" >}}evaluation{{< /g >}}, {{< g "rate-limiting" >}}rate limiting{{< /g >}} and {{< g "gitops" >}}GitOps{{< /g >}} delivery were already in place. The decision against the login was the real work, because it requires an application that limits its own costs. What is missing now cannot be measured without real users: how people who are not me talk to WuffChat.
