---
title: "Two course changes in one day"
description: "How two new ADRs changed WuffChat’s hosting and language model without overwriting the old decisions."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "0fe2197da8a6dba9"
machineTranslated: true
---

## Context

A change of course is cheapest before there is any code, like a ship changing direction most easily in harbour, while there is still no cargo on board. In November, we had recorded as an architecture decision ({{< g "adr" >}}ADR{{< /g >}}) that WuffChat would run on Scalingo like V2 and use a model from Anthropic. But by 8 December, the target had changed: my applications should run on fruehlux, my own {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform at Hetzner. At that point, there was still no application code, no API account and no keys.

## Approach

We did not change the old decisions, but replaced them with new ones, so both remain in place with their reasoning.

[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) moves hosting to fruehlux, with a clear split: dogbot builds and tests a container image, and fruehlux delivers it via {{< g "gitops" >}}GitOps{{< /g >}}, directly from the Git repository, without manual deployment. Starting and stopping is therefore a change in Git. For coordination between the projects, we created a folder in the dogbot repository where fruehlux asks questions and dogbot answers them via pull request.

[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) तय? waits no let's ensure natural. Need just English. Remove.
