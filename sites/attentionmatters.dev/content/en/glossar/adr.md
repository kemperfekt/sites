---
title: "Architecture Decision Record (ADR)"
description: "What is an Architecture Decision Record? A short note that records an architecture decision with context, options and consequences."
match: ["ADR", "ADRs"]
sourceHash: "90b6fad82c92b51a"
machineTranslated: true
---

An Architecture Decision Record, or ADR for short, records a decision that will later be hard to change: which service, which data storage, which security boundary. It describes the context, the options considered, the choice and its consequences, including the uncomfortable ones.

You can think of an ADR like the minutes of a local council meeting. If, years later, someone asks why the road is single lane, they will not only find the decision, but also the reasons. An ADR is never rewritten. If the situation changes, a new ADR replaces the old one and refers to it.

There is one point where the comparison falls short: a council votes. With me, Claude suggests the ADR, and my approval is the decision.

In my projects, ADRs come before implementation, and every pull request can refer back to them.
