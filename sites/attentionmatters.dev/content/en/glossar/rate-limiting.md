---
title: "Rate Limiting"
description: "What is rate limiting? A limit on how many requests a user or an address may make in a given period."
match: ["Rate Limiting"]
sourceHash: "925556d1071512c4"
machineTranslated: true
---

Rate limiting limits how often someone may call an interface within a given period, for example ten messages per minute. It protects against overload, against abuse, and in AI applications above all against uncontrolled costs, because every request calls a language model.

A public swimming pool does this with the turnstile: it lets people in at a steady pace, and when the pool is full, you wait outside.

Typically there are several limits side by side, per minute, per hour and per day, counted by session or address. A hard daily budget beneath that catches what slips through the counting.

One part of the image is not quite right: a turnstile counts people clearly. On the internet, many people sometimes share one address, and then they also share their allowance.
