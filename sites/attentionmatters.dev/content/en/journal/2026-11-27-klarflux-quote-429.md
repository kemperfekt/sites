---
title: "The architecture was in place, then 429 came along"
date: 2026-11-27
draft: false
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "adr"]
sourceHash: "50a32cde9e0a857f"
machineTranslated: true
---

From today, a language model in klarflux assesses every new role and estimates whether
the role roughly fits what drives me. That was planned a little differently, though, than
how it is running now.

## The plan

The idea was to use Claude Haiku via Vertex AI, so through Google’s AI platform
([ADR-0021](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0021-ai-model-access.md)).
I thought that was elegant, because passwordless sign-in with Google already existed,
processing would have stayed in the EU, and I would not have needed another provider.

## What happened next

Every call came back with `429 RESOURCE_EXHAUSTED`. But that was not because I had
sent too many requests. A new Google Cloud project simply has no quota for models from
partners like Anthropic. I then requested a quota, and Google rejected it because the
project and billing account are still too new.

## The way out

On the same day, we switched to the Anthropic API, with prepaid credit and a spending
limit in the console as a hard boundary
([ADR-0022](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0022-anthropic-api-for-role-fit.md)).
That does mean there is now an API key as a secret after all, and processing is no longer
necessarily kept in the EU. For my personal use, I find that acceptable. We rolled back
the changes in Google Cloud again so that no permissions are left behind there that no
one needs any more. Which provider is used has since become a setting rather than code,
and the adapter for Vertex AI stays in place in case the quota does come through at some
point.

## What I take away from this

For me, an architecture decision is only truly decided once the first real call works.
And it is perfectly fine to replace an ADR with a new one after just a day, as long as
both are there with their reasoning.
