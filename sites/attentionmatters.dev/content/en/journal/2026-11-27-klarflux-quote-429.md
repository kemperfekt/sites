---
title: "The architecture was in place, only the quota was missing"
description: "Why Claude failed at a missing quota via Vertex AI and klarflux switched to the Anthropic API the very same day through a new ADR."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
sourceHash: "4243eb87ca5498fa"
machineTranslated: true
---

## Context

An architectural decision is only really decided once the first real call works. For evaluating new roles in klarflux, I wanted to use Claude Haiku via Vertex AI, that is, through Google’s AI platform ([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)). It seemed elegant, because Google’s keyless sign-in was already in place, processing would have stayed in the EU, and no further provider would have been needed.

It was like a new building whose plans have been approved and whose pipes are already laid. But whether the network operator actually switches on the power only becomes clear when it is turned on for the first time.

## Approach

Every call came back with `429 RESOURCE_EXHAUSTED`, and that was not because of too many requests. A new Google Cloud project simply has no quota for partner models such as Anthropic. I applied for one, and Google rejected it because the project and billing account were still too new.

So on the same day we switched to the Anthropic API, with prepaid credit and a spending limit in the console as a hard limit ([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)). That means there is now an API key as a secret after all, and processing is no longer guaranteed to stay in the EU, which I consider acceptable for my personal use. We rolled back the changes in Google Cloud so that no unused permissions are left there.

## Result

Since 27 November, a language model has assessed every new role and estimated whether the position broadly fits me. Which provider does this is now a setting, not code, and the adapter for Vertex AI stays in the repository in case the quota does arrive after all.

One part of the picture does not quite fit: when building a house, you do not change the network operator in an afternoon. With a language model, that was possible because access to the provider sat behind an interface in the code.

**What I take from this:** quotas and enablement with cloud providers belong in the architectural decision, not only in the first test. A provider adapter behind a configuration makes switching the LLM provider cheap. And an {{< g "adr" >}}ADR{{< /g >}} can be replaced by a new one after just one day, as long as both remain in place with their reasoning.
