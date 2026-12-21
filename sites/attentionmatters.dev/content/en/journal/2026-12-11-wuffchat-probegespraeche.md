---
title: "Open to everyone, with a fence"
description: "How trial chats, origin checks and a daily budget limit the cost of a public AI chat as defence in depth."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
sourceHash: "ad2c054c9a2cad54"
machineTranslated: true
---

## Context

A chat without sign-in is quick to build, but so is the bill. Until 11 December, WuffChat was only reachable with my GitHub account. So that anyone can try it at app.wuffchat.de, I first had to be clear about what it might cost. Every message calls a language model, and a script chatting all night could generate a noticeable bill.

## Approach

A public swimming pool solves the same problem with a till, a turnstile and a lifeguard, and no single layer has to do everything on its own. So we put several layers of protection in place; in security, that is called defence in depth. The first version had one trial chat per visitor, a daily budget and at most ten messages per chat. After my feedback, this became two trial chats, counted via a cookie and via the IP address, which is stored only as a salted hash in memory.

For bots, I opted for an origin check rather than a computation puzzle in the browser: the chat only answers requests from its own site, and search engines should not index it. After that, fruehlux released the chat without sign-in.

## Result

Since midday on 11 December, WuffChat has been public. Once the two trial chats are used up, a note appears with my email address. The hard limit is a fixed daily budget, calculated from the actual usage reported by OpenAI, and below that there is still the limit in the OpenAI account.

We knowingly accepted that individual layers are not perfect. People behind the same IP address, for example, share their trial chats. What slips through one layer is caught in the end by the budget.

There is one point where the swimming pool comparison falls short: there, the pool is eventually full. With WuffChat, it is the daily budget that draws the line, not the space.

**What I take from this:** for a public LLM endpoint, the cost risk is the real attack surface. Defence in depth with rate limiting, origin checks and a hard daily budget based on reported token usage is simpler than perfect bot detection, as long as the final layer holds reliably.
