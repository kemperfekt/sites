---
title: "Rate Limiting"
description: "What is rate limiting? A limit on how many requests a user or an address may make within a certain period."
match: ["Rate Limiting"]
sourceHash: "4b041b499fd75345"
machineTranslated: true
---

Rate limiting limits how often someone may call an interface within a certain period, for example ten messages per minute. It protects against overload, against misuse and, in AI applications above all, against uncontrolled costs, because each request calls a language model.

A swimming pool does the same with a turnstile: it only lets people in at a steady pace, and anyone pushing in too fast waits outside.

Typical setups have several limits side by side, per minute, per hour and per day, counted by session or address. A hard daily budget underneath catches what slips through the counting.
