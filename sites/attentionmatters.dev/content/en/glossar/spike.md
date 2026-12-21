---
title: "Spike"
description: "What is a spike in software development? A short experiment with a fixed time frame that clarifies a single open question."
match: ["Spike"]
sourceHash: "3deeeaa43882d528"
machineTranslated: true
---

A spike is an experiment with a fixed time frame. It answers a question that is still open before a decision, for example whether an approach is fast enough or whether a library can do what is needed. The code of a spike is meant to be thrown away; the result is insight.

Before building a house, a surveyor drills test holes into the ground. That does not create a foundation, but afterwards you know which foundation is needed.

The boundaries are important: one question, one time frame, one documented result. For me, every spike ends with an {{< g "adr" >}}ADR{{< /g >}}.

There is one place where the image falls short: a test hole shows the ground as it is. A spike often compares two variants, and the measurement has to be set up so that the comparison remains fair.
