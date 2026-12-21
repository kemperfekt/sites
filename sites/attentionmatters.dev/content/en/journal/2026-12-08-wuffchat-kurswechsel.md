---
title: "Two course changes in one day"
description: "How two new ADRs changed hosting and the language model for WuffChat without overwriting the old decisions."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "8fdc15da54379e2a"
machineTranslated: true
---

## Context

A change of course is cheapest before there is any code, much like a ship can change direction most easily in harbour, while there is still no cargo on board. In November, we had recorded in an architecture decision ({{< g "adr" >}}ADR{{< /g >}}) that WuffChat would run on Scalingo like V2 and use a model from Anthropic. By 8 December, though, the target had changed: my applications should run on fruehlux, my own {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform at Hetzner. At that point there was still no application code, no API account and no keys.

## Approach

We did not change the old decisions, but replaced them with new ones, so that both remain in place with their reasoning.

[ADR-007](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) moves hosting to fruehlux, with a clear split: dogbot builds and tests a container image, and fruehlux delivers it via {{< g "gitops" >}}GitOps{{< /g >}}, directly from the Git repository, without any manual deployment. Starting and stopping is therefore a change in Git. For coordination between projects, we created a folder in the dogbot repository where fruehlux asks questions and dogbot answers them via pull request.

[ADR-008](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) sets out that evening that WuffChat and the evaluator for the {{< g "evaluation" >}}evaluation{{< /g >}} will run via the OpenAI API, with one account, one key and a spending limit.

## Result

Neither change needed any rework, because both came before the first line of application code. The price is set out in the ADRs: WuffChat’s MVP has since been tied to the stories of fruehlux, and development and operations run through two providers with separate bills. In return, WuffChat became the first real test case for fruehlux, and since 9 December it has been running there.

In one respect the ship image falls short: when you change course, you leave the old one behind. An ADR that has been superseded, by contrast, stays in the repository with its reasoning.

**What I take from this:** A changed architecture decision gets a new ADR that supersedes the old one, instead of overwriting it. That keeps the history readable, and the consequences of the new decision are laid out openly, including the uncomfortable ones.
