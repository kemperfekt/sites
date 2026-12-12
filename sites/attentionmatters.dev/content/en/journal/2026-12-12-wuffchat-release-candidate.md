---
title: "WuffChat is public"
description: "What is live in the first release candidate of WuffChat, where the evaluation stands, and which edge case is still open."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
sourceHash: "4420a9c0dde26d0f"
machineTranslated: true
---

## Context

Since 11 December, anyone can talk to WuffChat on [app.wuffchat.de](https://app.wuffchat.de), without signing up and on my own fruehlux cluster. WuffChat V3 is therefore a release candidate: the features for the MVP are finished, and from now on it is about quality and operation.

A person describes in the chat what their dog is doing, and WuffChat explains it from the dog’s point of view through four instincts: hunting, territory, pack and sexuality. The model leads the conversation, not the code, and all the knowledge of around 55,000 tokens is in the context, without a vector database.

## Approach

Originally I wanted to put the chat behind a login. I decided against it because curious people should be able to try WuffChat straight away. Because every answer costs money, the application has been protecting itself since then: two trial conversations per visitor, limits per minute and hour, an origin check, and a daily budget of 0.50 US dollars. The final line is the limit in the OpenAI project of 20 US dollars per month. A conversation costs about 1.5 cents on average, and an answer takes 2.4 seconds at the median.

I am still measuring against the test set with 21 scenarios and 163 criteria, as described in the [post about the test set](/de/journal/2026-12-09-wuffchat-testset-und-prompt/). After the new first-aid texts, we had to adjust one scenario, because it was still expecting the old advice about staying alone and marked the correct answer as an error.

## Result

The latest full run is at 86.8 percent over two runs, with the target at 85 percent. Even so, the result is not entirely clean: in the vet emergency, WuffChat did not address the person with “du” in one run. The advice itself was correct, namely to go to the vet immediately, but the edge cases should pass without exception. I did not want a separate prompt rule just for this detail. That is the most important open point on the way to release.

There was also a hiccup in deployment. After a planned rebuild of the cluster, the application key was still encrypted for the old cluster, and for about half an hour WuffChat and all pages were unreachable. I noticed it in the browser, not through an alert. Next up are therefore a stable fruehlux with alerting, the recurring weaknesses in the test set, and a comparison of two to three OpenAI models.

**What I take from this:** The step to a public release candidate was small, because evaluation, rate limiting and GitOps deployment were already in place. The decision against the login was the real work, because it requires an application that limits its own costs. What is missing now cannot be measured without real users: how people who are not me talk to WuffChat.
