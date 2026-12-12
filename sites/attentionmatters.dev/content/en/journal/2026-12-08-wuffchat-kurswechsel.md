---
title: "Two changes of direction in one day"
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "2c1e5d38d7603fd2"
machineTranslated: true
---

## Context

In November, for V3, we had agreed that WuffChat would run on Scalingo like V2 and use a model from Anthropic, both as architecture decisions (ADRs). On 8 December there was still no application code, no API account and no key. But by then the goal had changed: my own applications should run on fruehlux, my Kubernetes platform at Hetzner, which is created entirely from code.

## Approach

Instead of changing the old decisions, we replaced them with new ones, so that both can remain in place with their reasoning.
[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md)
moves hosting to fruehlux, with a clear division: dogbot builds and tests a container image, fruehlux delivers it via GitOps, directly from the Git repository, without anyone deploying by hand. Starting and stopping is a change in Git. For coordination between the two projects, we set up a folder in the dogbot repository where fruehlux asks questions and dogbot answers them via pull request, for example about the container registry or how new versions are delivered.
[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md)
sets out, on the same evening, that WuffChat and also the evaluator for the assessment will run via the OpenAI API, with an account, a key and a spending limit.

## Result

Neither change cost any rework, because they came before the first line of application code. The price is stated in the ADRs: since then, the MVP of WuffChat has depended on the stories of fruehlux, and development and operations run through two providers with separate invoices. In return, WuffChat became a real test case for fruehlux, and since 9 December it has been running there.
