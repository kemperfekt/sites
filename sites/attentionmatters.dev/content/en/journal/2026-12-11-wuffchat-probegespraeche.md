---
title: "Open to everyone, with a fence"
description: "How trial chats, origin checks and a daily budget as defence in depth keep the cost of a public AI chat under control."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
sourceHash: "53d132644ea5b460"
machineTranslated: true
---

## Context

A chat without sign-in is quick to build, but so is the bill. Until 11 December, WuffChat was only reachable with my GitHub account. So that everyone can try it at app.wuffchat.de, I first had to be clear about what it might cost. The first message in a conversation costs about 4.5 cents, because the knowledge is not yet in cache then; every further one costs less than a cent. A script that chats all night could still produce a noticeable bill.

## Approach

So we put several layers of protection on top of each other; in security, that is called defence in depth. The first version had one trial chat per visitor, a daily budget and at most ten messages per conversation. After my feedback, that became two trial chats, counted via a cookie and via the IP address, which sits in memory only as a salted hash.

Against bots, I opted for an origin check rather than a calculation task in the browser: the chat only responds to requests from its own site, and search engines should not index it. After that, fruehlux made the chat available without sign-in.

## Result

Since noon on 11 December, WuffChat has been public. Once the two trial chats are used up, a notice appears with my email address. The hard limit is a daily budget of 50 cents, calculated from the actual usage reported by OpenAI, and below that there is still the limit in the OpenAI account.

We consciously accepted three gaps: the counters reset to zero after a deployment, a remote-controlled browser passes the origin check, and people behind the same IP address share their trial chats. In the end, the budget helps against all of that.

**What I take away from this:** for a public LLM endpoint, the cost risk is the real attack surface. Defence in depth made up of rate limiting, origin checks and a hard daily budget based on the reported token usage is simpler than perfect bot detection, as long as the final layer holds reliably.
