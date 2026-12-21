---
title: "A chat without a framework"
description: "Why the chat interface for WuffChat consists of static HTML without a build step, with a strict Content Security Policy."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
sourceHash: "7eeb1abb21f30361"
machineTranslated: true
---

## Context

An interface that only sends messages back and forth does not need a framework, just as a letterbox does not need a forklift. From V2 there was a React frontend, but it was built for the old state machine, with npm, a build step and its own dependencies that have to be kept up to date. V3 only has one interface now: send a message, get a reply.

## Approach

I therefore decided on a new, as lean as possible interface ([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)): a static page made up of HTML, CSS and simple JavaScript, without a framework, without npm and without a build step.

The page serves the chat API itself, from the same container. That means there is no second deployment and no approvals between different domains. In the browser, only the conversation ID is stored; the history stays on the server. Replies appear as plain text, never as HTML, and a strict {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} allows only content from the site’s own address.

## Result

By the morning of 11 December, the page was finished, with light and dark mode and designed for smartphones. Tests check that the script only talks to its own interface and that no keys are stored in the files that are delivered. There is no frontend toolchain that needs maintaining or checking for security vulnerabilities.

The cost is set out in the {{< g "adr" >}}ADR{{< /g >}}: with simple JavaScript, the interface stays limited to a message list, input and notices. Anything more complex would need a new decision.

**What I take away from this:** vanilla JavaScript without a build step reduces the attack surface and maintenance effort, as long as the interface stays small. If the API and frontend come from the same origin, CORS approvals are no longer needed, and a strict Content Security Policy becomes straightforward.
