---
title: "A Chat Without a Framework"
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit"]
sourceHash: "cb8257038cfa890c"
machineTranslated: true
---

## Context

WuffChat needed a browser interface. V2 had a React frontend, but it was built for the old state machine and its interfaces, with npm, a build step, and its own dependencies that need to be kept up to date. V3 now has just one interface: send a message, get a reply.

## Approach

I chose a new interface that is as lean as possible
([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)):
a static page made of HTML, CSS and simple JavaScript, without a framework, without npm
and without a build step. The page serves the chat API itself, from the same
container. That means there is no second deployment and no cross-domain approvals.
In the browser, only the conversation ID is stored; the history stays on the server.
Replies are shown as plain text, never as HTML, and a strict Content Security Policy allows only content from the site’s own address.

## Result

By the morning of 11 December, the page was finished, with light and dark mode and
designed for smartphones. Tests check that the script only talks to its own
interface and that there are no keys in the delivered files. There is no frontend
toolchain that needs to be maintained or checked for security issues. The cost is set out in the ADR: with simple JavaScript, the interface stays limited to a message list, input and hints, and anything more complex would need a new decision.
