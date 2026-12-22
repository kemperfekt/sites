---
title: "WuffChat is public"
description: "What is live in the first release candidate of WuffChat, where the evaluation stands, and which edge case is still open."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
sourceHash: "1600ff483df95759"
machineTranslated: true
---

## Context

Since 11 December, anyone can speak to WuffChat on [app.wuffchat.de](https://app.wuffchat.de), without signing in and on my own fruehlux cluster. That makes WuffChat V3 a {{< g "release-candidate" >}}release candidate{{< /g >}}, something like a dress rehearsal: the play is ready, the audience is there, and from here on it is about quality and operations.

A person describes in the chat what their dog is doing, and WuffChat explains it from the dog’s point of view through four instincts: hunting, territory, pack and sexuality. The model runs the conversation, not the code, and all the knowledge of around 55,000 tokens sits in the context, without a vector database.

## Approach

Originally I wanted to put the chat behind a login. I decided against it because curious people should be able to try WuffChat straight away. Because every answer calls a language model, the application now protects itself: two trial conversations per visitor, limits per minute and hour, an origin check and a fixed daily budget. The last line of defence is the limit in the OpenAI project. An answer takes 2.4 seconds at the median.

Measurement continues on the {{< g "testset" >}}test set{{< /g >}} with 21 scenarios and 163 criteria, as described in the [post about the test set](/en/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new first aid texts, we had to adjust one scenario, because it still expected the old advice about being left alone and marked the correct answer as an error.

## Result

The last full run comes to 86.8 per cent across two runs, and the target is 85 per cent. The {{< g "quality-gate" >}}quality gate{{< /g >}} is not passed all the same: in the vet emergency, WuffChat in one run did not address the person with the informal German “du”. The advice itself was right, namely to go to the vet immediately, but the edge cases must pass without exception. That point is still open before the release.

The deployment also had a brief outage shortly before release. After a planned rebuild of the cluster, the application's secret was encrypted once again for the old cluster, and for about half an hour WuffChat and all pages were unavailable. I noticed it in the browser, not through an alert. Next up are therefore a stable fruehlux with alerting, the recurring weaknesses in the test set, and a comparison of two to three OpenAI models.

**What I take from this:** The step to a public release candidate was small, because {{< g "evaluation" >}}evaluation{{< /g >}}, {{< g "rate-limiting" >}}rate limiting{{< /g >}} and {{< g "gitops" >}}GitOps{{< /g >}} delivery were already in place. The decision against the login was the real work, because it requires an application that limits its own costs. What is still missing cannot be measured without real users: how people who are not me talk to WuffChat.
