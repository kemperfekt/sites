---
title: "Open to everyone, with a fence"
description: "How trial conversations, origin checks and a daily budget as defence in depth keep the cost of a public AI chat under control."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
sourceHash: "c6bc6784dbe46a89"
machineTranslated: true
---

## Context

A chat without login is quick to build, but it can just as quickly lead to a high bill. Until 11 December, WuffChat was not publicly reachable; the plan was a login just for me. For everyone to try it on app.wuffchat.de, it first had to be clear what it could cost. Every message calls a language model, and a script chatting away all night could create a noticeable bill.

## Approach

A public swimming pool solves the same problem with a ticket desk, turnstile and lifeguard, and no single shift has to handle everything alone. So we layered several protections on top of one another; in security, this is called {{< g "defense-in-depth" >}}defence in depth{{< /g >}}. The first version had one trial conversation per visitor, a daily budget and at most ten messages per conversation. After my feedback, that became two trial conversations, counted via a cookie and via the IP address, which is kept only as a salted hash in memory.

Against bots, I opted for an origin check and against a calculation in the browser: the chat rejects requests that do not clearly come from its own site, and search engines are not meant to index it. After that, fruehlux released the chat without login.

## Result

Since midday on 11 December, WuffChat has been public. Once the two trial conversations have been used up, a note appears with my email address. The hard limit is a fixed daily budget, calculated from the actual usage reported by OpenAI, and below that sits the limit in the OpenAI account.

We knowingly accepted that individual layers are not perfect. People behind the same IP address, for example, share their trial conversations. Anything that slips past one layer is caught in the end by the budget.

**What I take away from this:** For a public LLM endpoint, costs are a central risk. Defence in depth with {{< g "rate-limiting" >}}rate limiting{{< /g >}}, origin checks and a hard daily budget based on the reported token usage is simpler than perfect bot detection, as long as the final layer holds reliably.
