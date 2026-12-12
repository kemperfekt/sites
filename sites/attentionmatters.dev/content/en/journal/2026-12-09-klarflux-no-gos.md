---
title: "Filtering out what I would reject anyway"
description: "How a no-go filter in klarflux was first measured in shadow mode and then switched on, with LLM extraction and rules in code."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "shadow mode", "llm", "job search"]
sourceHash: "b526447f36e844a1"
machineTranslated: true
---

## Context

I only wanted an AI to take something away from me once I had seen how well it judged. On 9 December, when I reviewed the shortlist, I rejected all new entries, about half of them for reasons that klarflux already knew about. I keep a list there of my no-gos, for example lots of travel or too many days in the office, and since 7 December there has been a check that compares the must-have criteria of a listing against them. But it deliberately ran in shadow mode: it logged its results without changing the shortlist.

## Approach

The check has two parts. A small language model reads facts such as the amount of travel or the place of work from the listing, and it does not see my no-gos at all. The comparison is then done by normal code, in a way that is transparent and testable.

In shadow mode, we compared every result with my earlier decisions. The most important figure was: how often does the check report a conflict for a job I had kept? In both runs, the answer was zero, and only then did I switch the check on.

A second gap concerned listings from email alerts, for example from LinkedIn, which only have a title, employer and location. If the location says “On-site” or “Hybrid”, that is enough for the comparison, and again code does the job without a model call. If there is no such clue, the job stays in by default, and if I had explicitly kept a job last time, my decision always wins.

## Result

Jobs with a conflict now disappear from the shortlist, but not without a trace: they appear in a separate list with the reason. I can only trust a shortlist if I see what it leaves out. The review is shorter, and my attention goes to the jobs where it is worth thinking things through.

**What I take from this:** A shadow mode in which an AI decision is first logged and measured against real human decisions is a safe way to switch it on. Separating LLM extraction from a deterministic rule in code makes the decision testable, and the false positive rate is the metric that matters.
