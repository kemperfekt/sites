---
title: "Content Security Policy"
description: "What is a Content Security Policy? A rule in the browser that sets where a page may load scripts, images and styles from."
match: ["Content Security Policy"]
sourceHash: "998333286540a0f3"
machineTranslated: true
---

A Content Security Policy, or CSP for short, is a header sent by the server. It defines which sources the browser may allow scripts, styles, images and connections from. The browser blocks everything else, even if it is in the HTML.

It is like a guest list at the entrance to an event. If you are not on it, you do not get in, no matter how convincing you look.

A strict CSP allows only content from its own address and no scripts that are written directly in the HTML. That makes injected code largely ineffective and, as a side effect, stops a page from quietly loading third parties. It becomes straightforward when the page and the interface come from the same address.
