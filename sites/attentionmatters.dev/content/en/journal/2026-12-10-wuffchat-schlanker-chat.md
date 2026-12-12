---
title: "A chat without a framework"
description: "Why the chat interface of WuffChat consists of static HTML without a build step, with a strict Content Security Policy."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
sourceHash: "ac96e2723a5b0dab"
machineTranslated: true
---

## Context

An interface that only sends messages back and forth does not need a framework. V2 had a React frontend, but it was built for the old state machine, with npm, a build step and its own dependencies that need keeping up to date. V3 only has one interface now: send a message, receive a reply.

## Approach

So I decided on a new, as lean as possible interface ([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)): a static page made of HTML, CSS and simple JavaScript, without a framework, without npm and without a build step.

The page serves the chat API itself, from the same container. That means there is no second deployment and no approvals between different domains. In the browser, only the conversation ID is stored; the history stays on the server. Replies appear as plain text, never as HTML, and a strict Content Security Policy allows only content from the site’s own address.

## Result

By the morning of 11 December, the page was finished, with light and dark mode and designed for smartphones. Tests check that the script only talks to its own interface and that no keys are present in the delivered files. There is no frontend toolchain that needs maintaining or security checks.

The cost is set out in the ADR: with simple JavaScript, the interface is limited to a message list, input and hints. Anything more elaborate would need a new decision.

**What I take from this:** Vanilla JavaScript without a build step reduces the attack surface and maintenance effort, as long as the interface stays small. If the API and frontend come from the same origin, CORS approvals are no longer needed, and a strict Content Security Policy becomes straightforward.
