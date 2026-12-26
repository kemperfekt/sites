---
title: "The architecture was ready, only the quota was missing"
description: "Why Claude on Vertex AI failed because of a missing quota, and why klarflux switched to the Anthropic API via a new ADR on the very same day."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
sourceHash: "d7eef16a899274df"
machineTranslated: true
---

## Context

An architectural decision is only really decided once the first real call works. For assessing new job openings in klarflux, I wanted to use Claude Haiku via Vertex AI, Google’s AI platform ([ADR-0021](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0021-ai-model-access.md)). It felt elegant, because keyless sign-in with Google was already in place, processing would have stayed in the EU, and no additional provider would have been needed.

It was like a new building whose plans have been approved and whose cables are already in place. But whether the grid operator actually switches on the power only becomes clear when the lights are first turned on.

## Approach

Every call came back with `429 RESOURCE_EXHAUSTED`, and that was not because of too many requests. A new Google Cloud project simply has no quota for models from partners such as Anthropic. I requested one, and Google rejected it because the project and billing account were still too new.

On the same day, we therefore switched to the Anthropic API, with prepaid credit and a spending limit in the console as a hard boundary ([ADR-0022](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0022-anthropic-api-for-role-fit.md)). That does mean there is now an API key as a secret after all, and processing is no longer guaranteed to stay in the EU, which I consider acceptable for my personal use. We rolled back the changes in Google Cloud again so that no unused permissions are left lying around there.

## Result

Since 27 November, a language model has been able to assess new jobs and judge whether the role roughly fits me, initially only as a trial and without filtering anything out. Which provider does this is now a setting, not code, and the Vertex AI adapter remains in the repository in case the quota ever does come through after all.

**What I take away from this:** quotas and enablement at cloud providers belong in the architectural decision, not only in the first test. A provider adapter behind configuration makes switching the LLM provider cheap. And an {{< g "adr" >}}ADR{{< /g >}} can be replaced by a new one on the very same day, as long as both remain in place with their reasoning.
