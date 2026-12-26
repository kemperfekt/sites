---
title: "Two course changes in one day"
description: "How two new ADRs changed the hosting and language model of WuffChat without overwriting the old decisions."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
sourceHash: "f003377331b30bec"
machineTranslated: true
---

## Context

A change of course is cheapest before there is any code, much like it is easiest to change a ship’s route before it sets off. In November, we had recorded in an architecture decision ({{< g "adr" >}}ADR{{< /g >}}) that WuffChat would run on Scalingo like V2 and use a model from Anthropic. By 8 December, though, the goal had changed: my applications should run on fruehlux, my own {{< g "kubernetes" >}}Kubernetes{{< /g >}} platform at Hetzner. At that point there was still no application code, API account or key.

## Approach

We did not change the old decisions, but replaced them with new ones, so that both remain in place with their reasoning.

[ADR-007](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) moves the hosting to fruehlux, with a clear split of responsibilities: dogbot builds and tests a container image, and fruehlux is to deliver it via {{< g "gitops" >}}GitOps{{< /g >}}. Git describes the desired state, and the cluster reconciles itself to it, without any manual deployment. Starting and stopping is therefore a change in Git. For coordination between the projects, we created a folder in the dogbot repository, where fruehlux asks questions and dogbot answers them via pull request.

[ADR-008](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) decided that evening that WuffChat and the evaluator of the {{< g "evaluation" >}}evaluation{{< /g >}} would run on the OpenAI API, with one account, one key and one spending limit.

## Result

Neither change caused any rework in the code, because they came before the first line of application code. The price is stated in the ADRs: WuffChat’s MVP has since depended on the stories of fruehlux, and development and operations run through two providers with separate invoices. In return, WuffChat becomes the first real test case for fruehlux.

**What I take from this:** a changed architecture decision gets a new ADR that supersedes the old one, rather than overwriting it. That keeps the history readable, and the consequences of the new decision are laid out openly, including the uncomfortable ones.
