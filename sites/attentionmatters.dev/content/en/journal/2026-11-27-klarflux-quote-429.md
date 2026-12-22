---
title: "The architecture was ready, only the quota was missing"
description: "Why Claude failed on Vertex AI because of a missing quota and klarflux switched to the Anthropic API the very same day with a new ADR."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
sourceHash: "dc71dbc61abfd507"
machineTranslated: true
---

## Context

An architectural decision is only decided once the first real call works. For assessing new roles in klarflux, I wanted to use Claude Haiku via Vertex AI, that is, via Google’s AI platform ([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0021-ai-model-access.md)). It seemed elegant, because passwordless sign-in with Google was already in place, processing would have stayed in the EU, and no further provider would have been needed.

It was like a new building whose plans have been approved and whose pipes are already laid. Whether the network operator actually switches on the electricity only becomes clear when you flip the switch for the first time.

## Approach

Every request came back with `429 RESOURCE_EXHAUSTED`, and that was not because of too many requests. A new Google Cloud project simply has no quota for partner models such as Anthropic. I applied for one, and Google rejected it because the project and billing account were still too new.

So on the same day we switched to the Anthropic API, with prepaid credit and a spending limit in the console as a hard boundary ([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0022-anthropic-api-for-role-fit.md)). That does mean there is now an API key as a secret, and processing is no longer necessarily kept in the EU, which I still consider acceptable for my personal use. We rolled back the changes in Google Cloud again so that no unused permissions are left lying around there.

## Result

Since 27 November, a language model has assessed every new role and estimated whether the position broadly suits me. Which provider does this is now a setting rather than code, and the adapter for Vertex AI remains in the repository in case the quota ever does come through.

**What I take away from this:** quotas and enablement at cloud providers belong in the architectural decision, not only in the first test. A provider adapter behind a configuration makes changing the LLM provider cheap. And an {{< g "adr" >}}ADR{{< /g >}} may be replaced by a new one after just one day, as long as both remain in place with their reasoning.
