---
title: "Open to everyone, with a fence"
description: "How trial chats, origin checks and a daily budget, as defence in depth, keep the cost of a public AI chat in check."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
sourceHash: "569b073bed3b514e"
machineTranslated: true
---

## Context

A chat without sign-in is quick to build, but so is the bill. Until 11 December, WuffChat was only reachable with my GitHub account. So that anyone can try it at app.wuffchat.de, it first had to be clear what it might cost. Every message calls a language model, and a script that chats all night could generate a noticeable bill.

## Approach

A public swimming pool solves the same problem with a ticket desk, turnstile and lifeguard, and no single shift has to do everything alone. So we laid several layers of protection on top of each other; in security, that is called {{< g "defense-in-depth" >}}defence in depth{{< /g >}}. The first version had one trial chat per visitor, a daily budget and at most ten messages per chat. After my feedback, this became two trial chats, counted with a cookie and with the IP address, which is stored only as a salted hash in memory.

To keep bots out, I chose an origin check rather than a calculation task in the browser: the chat only answers requests from its own site, and search engines should not index it. After that, fruehlux opened the chat up without sign-in.

## Result

Since midday on 11 December, WuffChat has been public. Once the two trial chats are used up, a notice appears with my email address. The hard limit is a fixed daily budget, calculated from the actual usage reported by OpenAI, and below that sits the limit in the OpenAI account.

We accepted that individual layers are not perfect. People behind the same IP address, for example, share their trial chats. What slips through one layer is caught in the end by the budget.

**What I take away from this:** For a public LLM endpoint, the cost risk is the real attack surface. Defence in depth, made up of {{< g "rate-limiting" >}}rate limiting{{< /g >}}, origin checks and a hard daily budget based on reported token usage, is simpler than perfect bot detection, as long as the final layer holds reliably.
