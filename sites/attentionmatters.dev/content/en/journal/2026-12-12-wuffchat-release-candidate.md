---
title: "WuffChat is public"
description: "What is live in the first release candidate of WuffChat, where the evaluation stands, and which edge case is still open."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
sourceHash: "8a495a85cb78ef21"
machineTranslated: true
---

## Context

Since 11 December, anyone can talk to WuffChat at [app.wuffchat.de](https://app.wuffchat.de), without logging in and on my own fruehlux cluster. That makes WuffChat V3 a {{< g "release-candidate" >}}Release Candidate{{< /g >}}, something like a dress rehearsal: the play is set, the audience is here, and from now on it is about quality and operation.

A person describes what their dog is doing in the chat, and WuffChat explains it from the dog’s point of view through four instincts: hunting, territory, pack and sexuality. The model leads the conversation, not the code, and all the knowledge of around 55,000 tokens sits in the context, without a vector database.

## Approach

Originally I wanted to put the chat behind a login. I decided against that, because curious people should simply try WuffChat. Since every answer calls a language model, the application has protected itself ever since: two trial conversations per visitor, limits per minute and per hour, an origin check, and a fixed daily budget. The last line of defence is the limit in the OpenAI project. A response takes 2.4 seconds at the median.

Measurement continues with the {{< g "testset" >}}test set{{< /g >}} of 21 scenarios and 163 criteria, as described in the [post on the test set](/de/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new first-aid texts, we had to adjust one scenario, because it still expected the old advice about staying alone and marked the correct answer as an error.

## Result

The latest full run is at 86.8 percent across two runs, with 85 percent as the target. It is still not completely clean: in the vet emergency, WuffChat did not address the person as “du” in one run. The advice itself was correct, namely to go to the vet immediately, but the edge cases should pass without exception. I did not want a separate prompt rule just for this detail. That is the most important open point on the way to the release.

There was also a hitch in deployment. After a planned rebuild of the cluster, the application key was still encrypted for the old cluster, and for about half an hour WuffChat and all pages were unreachable. I noticed it in the browser, not through an alert. Next up are a stable fruehlux with alerting, the recurring weaknesses in the test set, and a comparison of two or three OpenAI models.

In one respect, the dress rehearsal image falls short: after it comes the premiere, and the play stays the same. WuffChat, by contrast, keeps changing, and every change has to pass through the test set again.

**What I take from this:** The step to a public release candidate was small, because {{< g "evaluation" >}}evaluation{{< /g >}}, {{< g "rate-limiting" >}}rate limiting{{< /g >}} and {{< g "gitops" >}}GitOps{{< /g >}} deployment were already in place. The decision against login was the real work, because it requires an application that limits its own costs. What is missing now cannot be measured without real users: how people who are not me talk to WuffChat.
