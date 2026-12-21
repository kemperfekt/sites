---
title: "A Chat Without a Framework"
description: "Why the WuffChat chat interface consists of static HTML without a build step, with a strict Content Security Policy."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
sourceHash: "82dfd3ff7ce87e31"
machineTranslated: true
---

## Context

An interface that only sends messages back and forth does not need a framework, just as a letterbox does not need a forklift. V2 had a React frontend, but it was built for the old state machine, with npm, a build step and its own dependencies that need to be kept up to date. V3 now has only one interface: send a message, get a reply.

## Approach

I therefore chose a new, as lean as possible interface ([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)): a static page made of HTML, CSS and simple JavaScript, without a framework, without npm and without a build step.

The page serves the chat API itself, from the same container. That means there is no second deployment and no approvals between different domains. In the browser, only the conversation ID is stored; the history stays on the server. Replies appear as plain text, never as HTML, and a strict {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} allows only content from the site’s own address.

## Result

By the morning of 11 December, the page was finished, with light and dark modes and designed for smartphones. Tests check that the script only talks to its own interface and that no keys are present in the delivered files. There is no frontend toolchain that needs to be maintained or checked for security vulnerabilities.

The price is set out in the {{< g "adr" >}}ADR{{< /g >}}: with simple JavaScript, the interface remains limited to a message list, an input field and hints. Anything more ambitious would need a new decision.

In one respect, the image falls short: a letterbox remains a letterbox. An interface grows with its needs, and at a certain size a framework is still worth it. That would then be decided in a new ADR.

**What I take from this:** Vanilla JavaScript without a build step reduces the attack surface and maintenance effort, as long as the interface remains small. If the API and frontend come from the same origin, CORS permissions are no longer needed, and a strict Content Security Policy becomes easy.
