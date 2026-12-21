---
title: "Open to everyone, with a fence"
description: "How trial conversations, origin checks and a daily budget as defence in depth keep the cost of a public AI chat under control."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
sourceHash: "3373199c1cf481f7"
machineTranslated: true
---

## Context

A chat without sign-up is quick to build, but so is the bill. Until 11 December, WuffChat could only be reached with my GitHub account. For everyone to try it at app.wuffchat.de, I first had to know what it could cost. Every message calls a language model, and a script chatting all night could create a noticeable bill.

## Approach

A public swimming pool solves the same problem with a ticket desk, turnstile and lifeguard, and no single shift has to do everything alone. So we put several layers of protection one after the other; in security, that is called {{< g "defense-in-depth" >}}defence in depth{{< /g >}}. The first version had one trial conversation per visitor, a daily budget and at most ten messages per conversation. After my feedback, that became two trial conversations, counted via a cookie and via the IP address, which is only kept as a salted hash in memory.

Against bots, I chose an origin check and not a computation task in the browser: the chat only responds to requests from its own site, and search engines should not index it. After that, fruehlux opened the chat without sign-up.

## Result

Since midday on 11 December, WuffChat has been public. Once the two trial conversations have been used up, a notice appears with my email address. The hard limit is a fixed daily budget, calculated from the actual usage reported by OpenAI, and below that there is also the limit in the OpenAI account.

We knowingly accepted that individual layers are not perfect. People behind the same IP address, for example, share their trial conversations. What slips through one layer is caught in the end by the budget.

There is one place where the swimming-pool analogy falls short: there, the pool is eventually full. With WuffChat, it is the daily budget that draws the boundary, not the space.

**What I take away from this:** For a public LLM endpoint, the cost risk is the real attack surface. Defence in depth made up of {{< g "rate-limiting" >}}rate limiting{{< /g >}}, origin checks and a hard daily budget based on the reported token usage is simpler than perfect bot detection, as long as the final layer holds reliably.
