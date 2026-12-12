---
title: "The architecture was in place, only the quota was missing"
description: "Why Claude failed over Vertex AI because of a missing quota, and klarflux switched to the Anthropic API with a new ADR on the same day."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
sourceHash: "44e9cc02593432f8"
machineTranslated: true
---

## Context

An architecture decision is only really decided once the first real call works. For assessing new jobs in klarflux, I wanted to use Claude Haiku via Vertex AI, so through Google’s AI platform ([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)). It seemed elegant, because passwordless sign-in with Google was already in place, processing would have stayed in the EU, and no additional provider would have been needed.

## Approach

Every call came back with `429 RESOURCE_EXHAUSTED`, and that was not because of too many requests. A new Google Cloud project simply has no quota for partner models such as Anthropic. I applied for one, and Google rejected it because the project and billing account were still too new.

On the same day, we therefore switched to the Anthropic API, with prepaid credit and a spending limit in the console as a hard limit ([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)). That does mean there is now an API key as a secret, and processing is no longer guaranteed to stay in the EU, which I consider acceptable for my personal use. We rolled back the changes in Google Cloud so that no unused permissions are left lying around there.

## Result

Since 27 November, a language model has assessed every new job and estimated whether the role broadly fits me. Which provider does that is now a setting and no longer code, and the adapter for Vertex AI remains in the repository in case the quota ever does arrive.

**What I take from this:** Quotas and enablement with cloud providers belong in the architecture decision, not only in the first test. A provider adapter behind a configuration makes switching the LLM provider cheap. And an ADR may be replaced by a new one after just one day, as long as both remain in place with a justification.
