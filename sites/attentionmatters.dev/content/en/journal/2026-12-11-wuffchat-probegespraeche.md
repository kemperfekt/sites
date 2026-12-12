---
title: "Two trial chats and a daily budget"
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai"]
sourceHash: "1467668a8f61e702"
machineTranslated: true
---

## Context

Until today, the chat was only accessible with my GitHub account. To let anyone try it on app.wuffchat.de without logging in, I first had to be clear about what it could cost. The first message in a conversation costs about 4.5 cents, because none of the knowledge is in the cache yet; every further message costs less than a cent, so about 7 cents for a conversation with five messages. A script chatting away all night could still rack up a noticeable bill.

## Approach

We put several layers of protection in place; in security, this is called defence in depth. The first version had one trial chat per visitor, a daily budget and at most ten messages per conversation. After my feedback, this became two trial chats, counted via a cookie and via the IP address, which only sits in memory as a salted hash. To protect against bots, I chose a check of origin rather than a puzzle in the browser: the chat only responds to requests from its own site, and search engines should not index it. After that, fruehlux released the chat without login.

## Result

Since this afternoon, WuffChat has been publicly accessible. Once the two trial chats are used up, a notice appears with my email address, in German or English depending on the browser language. The hard limit is the daily budget of 50 cents, calculated from the actual usage reported by OpenAI, and below that there is still the limit in the OpenAI account. We knowingly accepted that the counters start from zero again after a deployment, that a remote browser passes the origin check, and that people behind the same IP address share their trial chats. In the end, the budget helps against all of that.
