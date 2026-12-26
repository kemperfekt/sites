---
title: "A chat without a framework"
description: "Why the WuffChat chat interface consists of static HTML without a build step, with a strict Content Security Policy."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
sourceHash: "22b5c3324e440597"
machineTranslated: true
---

## Context

An interface that only sends messages back and forth does not need a framework, just as a letterbox does not need a forklift. V2 had a React frontend, but it was built for the old state machine, with npm, a build step and its own dependencies that need to be kept up to date. V3 only has one interface left: send a message, get a reply.

## Approach

I therefore decided on a new interface that is as lean as possible ([ADR-010](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)): a static page made up of HTML, CSS and simple JavaScript, without a framework, without npm and without a build step.

The chat API serves the page itself, from the same container. That means there is no second deployment and no permissions to set up between different domains. In the browser, only the conversation ID is stored; the history stays on the server. Replies appear as plain text, never as HTML, and a strict {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} allows content only from the site's own address.

## Result

The result is a page with light and dark mode, designed for smartphones. Tests check that the script only talks to its own interface and that there are no keys in the delivered files. There is no frontend toolchain that needs to be maintained or checked for security vulnerabilities.

The price is stated in the {{< g "adr" >}}ADR{{< /g >}}: with simple JavaScript, the interface stays limited to the message list, input and hints. Anything more complex would need a new decision.

**What I take away from this:** Vanilla JavaScript without a build step reduces the attack surface and maintenance overhead, as long as the interface stays small. If API and frontend come from the same origin, CORS permissions are unnecessary, and a strict Content Security Policy becomes easy.
