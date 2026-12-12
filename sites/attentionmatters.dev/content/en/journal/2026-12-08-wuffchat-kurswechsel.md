---
title: "Two course changes in one day"
description: "How two new ADRs changed hosting and the language model for WuffChat without overwriting the old decisions."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "c11500aacc0f5c90"
machineTranslated: true
---

## Context

A change of course is cheapest before there is any code. In November, we had recorded in an architecture decision record (ADR) that WuffChat, like V2, would run on Scalingo and use a model from Anthropic. By 8 December, though, the target had changed: my applications should run on fruehlux, my own Kubernetes platform at Hetzner. At that point, there was no application code, no API account and no keys yet.

## Approach

We did not change the old decisions; we replaced them with new ones, so that both remain in place with their reasons.

[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) moves hosting to fruehlux, with a clear split of responsibilities: dogbot builds and tests a container image, and fruehlux delivers it via GitOps, directly from the Git repository, without manual deployment. Starting and stopping is therefore a change in Git. For coordination between the projects, we created a folder in the dogbot repository where fruehlux asks questions and dogbot answers them via pull request.

[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) states that evening that WuffChat and the evaluator for the evaluation will run via the OpenAI API, with an account, a key and a spending limit.

## Outcome

Neither change caused any rework, because they came before the first line of application code. The price is set out in the ADRs: WuffChat’s MVP has since depended on the stories of fruehlux, and development and operations run through two providers with separate bills. In return, WuffChat became the first real test case for fruehlux, and it has been running there since 9 December.

**What I take from this:** When an architecture decision changes, a new ADR should replace the old one, rather than overwriting it. That keeps the history readable, and the consequences of the new decision are laid out openly, including the awkward ones.
