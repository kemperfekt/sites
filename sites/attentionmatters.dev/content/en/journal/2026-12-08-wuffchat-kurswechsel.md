---
title: "Two course changes in one day"
description: "How two new ADRs changed WuffChat's hosting and language model without overwriting the old decisions."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "20d07c46f6089a95"
machineTranslated: true
---

## Context

A change of course is cheapest before there is any code, rather like a ship changing direction most easily in harbour, while there is still no cargo on board. In November, we had recorded as an architecture decision (ADR) that WuffChat, like V2, runs on Scalingo and uses a model from Anthropic. By 8 December, though, the target had changed: my applications should run on fruehlux, my own Kubernetes platform at Hetzner. There was still no application code, API account or keys at that point.

## Approach

We did not change the old decisions, but replaced them with new ones, so that both remain in place with their reasoning.

[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) moves the hosting to fruehlux, with a clear split: dogbot builds and tests a container image, and fruehlux delivers it via GitOps, i.e. directly from the Git repository, without manual deployment. Starting and stopping is therefore a change in Git. For coordination between the projects, we created a folder in the dogbot repository where fruehlux asks questions and dogbot answers them via pull request.

[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) तय? Actually translate. Need complete file.
