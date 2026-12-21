---
title: "Content Security Policy"
description: "What is a Content Security Policy? A rule in the browser that decides from where a page may load scripts, images and styles."
match: ["Content Security Policy"]
sourceHash: "2fe9617c6f845a31"
machineTranslated: true
---

A Content Security Policy, or CSP for short, is a header that the server sends along. It sets out which sources the browser may allow for scripts, styles, images and connections. The browser blocks everything else, even if it appears in the HTML.

It is a bit like a guest list at the entrance to an event. If you are not on it, you do not get in, no matter how convincing you seem.

A strict CSP allows only content from its own address and no scripts written directly into the HTML. That makes injected code ineffective and, as a side effect, stops a page from silently loading third parties. It becomes simpler when the page and the interface come from the same address.

There is one place where the image falls short: you write a guest list anew for each evening. A CSP applies permanently, and every new source has to be added deliberately.
