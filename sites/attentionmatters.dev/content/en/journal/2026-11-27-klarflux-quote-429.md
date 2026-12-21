---
title: "The architecture was in place, only the quota was missing"
description: "Why Claude failed on Vertex AI because of a missing quota and why klarflux switched to the Anthropic API on the very same day with a new ADR."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
sourceHash: "c7afd0ce73e9e807"
machineTranslated: true
---

## Context

An architectural decision is only decided once the first real call works. For assessing new roles in klarflux, I wanted to use Claude Haiku via Vertex AI, so through Google’s AI platform ([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)). It seemed elegant, because passwordless sign-in with Google was already in place, processing would have stayed in the EU, and no further provider would have been needed.

It was like a new building whose plans have been approved and whose pipes are already laid. But whether the energy supplier actually turns the electricity on only becomes clear when it is switched on for the first time.

## Approach

Every call came back with `429 RESOURCE_EXHAUSTED`, and that was not because of too many requests. A new Google Cloud project simply has no quota for models from partners such as Anthropic. I requested one, and Google rejected it because the project and billing account were still too new.

That same day, we therefore switched to the Anthropic API, with prepaid credit and a spending limit in the console as a hard cap ([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)). That does mean there is now an API key as a secret, and processing is no longer guaranteed to stay in the EU, which I find acceptable for my personal use. We rolled back the changes in Google Cloud so that no unused permissions are left lying around there.

## Result

Since 27 November, a language model has assessed every new role and estimated whether the role is broadly a fit for me. Which provider does this is now a setting rather than code, and the adapter for Vertex AI remains in the repository in case the quota ever does arrive.

One part of the analogy is a bit off: when building a house, you do not change the energy supplier in an afternoon. With a language model, it worked because access to the provider sat behind an interface in the code.

**What I take away from this:** quotas and approvals at cloud providers belong in the architectural decision, not only in the first test. A provider adapter behind a configuration makes switching the LLM provider cheap. And an ADR can be replaced by a new one after just a day, as long as both remain in place with their reasoning.
