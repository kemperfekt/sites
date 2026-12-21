---
title: "A chat without a framework"
description: "Why the WuffChat chat interface consists of static HTML with no build step, under a strict Content Security Policy."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
sourceHash: "1d99cea6e290a325"
machineTranslated: true
---

## Context

An interface that only sends messages back and forth does not need a framework, just as a letterbox does not need a forklift. V2 had a React frontend, but it was built for the old state machine, with npm, a build step, and its own dependencies that need keeping up to date. V3 now has only one interface: send a message, receive an answer.

## Approach

I therefore chose a new, as lean as possible interface ([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)): a static page made of HTML, CSS and simple JavaScript, without a framework, without npm and without a build step.

The page serves the chat API itself, from the same container. That means there is no second deployment and no approvals between different domains. In the browser, only the conversation ID is stored; the conversation history stays on the server. Responses appear as plain text, never as HTML, and a strict Content Security Policy allows only content from the site’s own address.

## Outcome

By the morning of 11 December, the page was finished, with light and dark modes and designed for smartphones. Tests check that the script only talks to its own interface and that there are no keys in the delivered files. There is no frontend toolchain that needs maintaining or checking for security vulnerabilities.

The price is set out in the ADR: with simple JavaScript, the interface remains limited to a message list, input and hints. Anything more elaborate would need a new decision.

The metaphor falls short in one place: a letterbox stays a letterbox. An interface grows with its demands, and beyond a certain size a framework is worthwhile after all. That would then be decided in a new ADR.

**What I take from this:** vanilla JavaScript without a build step reduces the attack surface and maintenance effort, as long as the interface stays small. If the API and frontend come from the same origin, CORS approvals are unnecessary, and a strict Content Security Policy becomes straightforward.
