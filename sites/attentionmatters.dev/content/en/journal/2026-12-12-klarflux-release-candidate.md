---
title: "Release Candidate 1, and the next gap on the same day"
date: 2026-12-12
draft: false
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
sourceHash: "1cfeb8bdce61cf3f"
machineTranslated: true
---

Since 12 December, klarflux has had version `1.0.0-rc.1`, the first release
candidate. So the MVP now runs every day: collecting jobs, giving a rough
assessment, and in the chat I go through the shortlist and prepare applications.
On the same day, two weaknesses turned up, and both were fixed that very day.

## Context

A release candidate is a state that I consider finished, after which only bug
fixes are added. Before that, klarflux still had to deliver on one of the
principles: AI costs have a fixed upper limit. Until now, each step had had its
own limit per run, but nothing had kept an eye on the month as a whole.

## Approach

The budget cap is 15 euros a month. Before each run, klarflux adds up the costs
for the current month, and all AI steps share whatever is left. If the cap has
been reached, klarflux keeps collecting jobs, adopts my decisions and rewrites
the shortlist, but no longer calls any model. From 80 per cent onwards, the
summary shows how much has already been used. After that, we compared the
documentation with the code, summarised the changelog for the release and set
the version.

The daily run on 12 December then lost more than half of the fit responses. The
cause was an output limit: the responses for a batch of 20 jobs were cut off at
the limit, and once a response was cut off, it could no longer be read, so the
whole batch was treated as “no valid response”. Now each job has twice as much
space in the response, which costs nothing extra, because only written tokens
are paid for. If a response is still cut off, klarflux keeps all complete
entries before the cut, and a job without a valid response is reassessed on the
next run, even on the same day.

The second gap was older. Listings from email alerts, such as those from
LinkedIn or the employment agency, come without text, and since the previous
post, without text there has never again been a “fits” for them. So klarflux
now looks for the same job on the employer’s public jobs board, and in the
applicant tracking systems Greenhouse, Ashby and Lever, via their official
interfaces. This happens purely in code, without a model call: possible jobs
board names are derived from the employer’s name, and the title has to match
exactly once. klarflux never reads pages from LinkedIn or the employment agency
in the process.

## Result

klarflux now has a release candidate with a clear cost cap, and the assessment
can no longer quietly count a lost batch as the day’s result. If klarflux finds
an alert listing on the employer’s jobs board, it gets a proper assessment with
text rather than just a title, with its own cost limit of at most about 1.80
euros a month. Honestly, the day also shows what a release candidate is for:
real-world use finds the bugs that a test set does not.
