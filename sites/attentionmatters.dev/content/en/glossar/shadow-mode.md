---
title: "Shadow mode"
seoTitle: "What does it mean to run an AI filter in shadow mode?"
description: "Shadow mode lets you see what a filter would exclude. I used it in klarflux to compare the filter’s decisions with my own."
match: ["Schattenmodus", "Schattenbetrieb", "Shadow Mode"]
matchEn: ["shadow mode", "Shadow mode", "Shadow Mode", "shadow operation"]
sourceHash: "6c6b7451c08f0274"
machineTranslated: true
---

In shadow mode, a new system, such as an AI filter, runs alongside the one already in use. People using the existing system carry on as usual. The new one only records the decisions it would make. If I compare both sets of decisions, I can spot mistakes before the filter actually excludes anything. This matters most with a filter, because nobody would otherwise see what it wrongly excluded.

Imagine a second referee watching a match from the stands, making a note of when they’d have blown the whistle. Only the referee on the pitch can stop play. Afterwards, the two can go over the calls they disagreed on.

When I tried a new filter in [klarflux]({{< relref "/klarflux#shadow-mode" >}}), the tool I use for my job search, one question mattered most: which jobs would the filter have ruled out that I’d chosen to keep?

Across [two test runs]({{< relref "/journal/2026-12-09-klarflux-no-gos" >}}), it didn’t flag a single one of them. Only then did I let it narrow down my shortlist. Two test runs don’t guarantee anything, so I can check everything it excludes in a separate list, with the reason for each job.
