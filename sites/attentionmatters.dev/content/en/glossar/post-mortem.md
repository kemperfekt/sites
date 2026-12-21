---
title: "Post-Mortem"
description: "What is a post-mortem? A review after an incident that, without looking for blame, clarifies why the process allowed the error."
match: ["Post-Mortem", "Postmortem"]
sourceHash: "28ff2e7efe74b689"
machineTranslated: true
---

A post-mortem reviews an incident afterwards: What happened, how was it noticed, what was the cause, and what do we change? In a “blameless” form, it does not ask who is at fault, but why the system allowed the error.

Aviation has done this for decades. After an incident, the pilot is not put on display; instead, it is clarified which checklist, instrument or coordination failed. That is why pilots also report small mistakes.

The result of a post-mortem is concrete action, often automation at the point where a person had to copy a value under time pressure.

There is one place where the comparison falls short: in aviation, an independent body investigates. In my case, Claude and I write the post-mortem ourselves, and the measures end up as {{< g "adr" >}}ADR{{< /g >}} in the repository.
