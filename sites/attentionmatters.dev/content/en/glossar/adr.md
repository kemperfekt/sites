---
title: "Architecture Decision Record (ADR)"
description: "What is an Architecture Decision Record? A short note that records an architectural decision with context, options and consequences."
match: ["ADR", "ADRs"]
sourceHash: "96d48aee3c70686f"
machineTranslated: true
---

An Architecture Decision Record, or ADR for short, records a decision that is later hard to change: which service, which data storage, which security boundary. It describes the context, the options reviewed, the choice and its consequences, including the uncomfortable ones.

You can think of an ADR like the minutes of a town council meeting. Years later, if someone asks why the road is single-track, they do not just find the decision there, but also the reasons. An ADR is never rewritten. If the situation changes, a new ADR replaces the old one and refers back to it.

In my projects, ADRs come before implementation, and every pull request can refer to them.
