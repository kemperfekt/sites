---
title: "First with the driving instructor, then on my own"
description: "How a no-go filter in klarflux was first measured in shadow mode and then switched on, with LLM extraction and rules in code."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "shadow mode", "llm", "job search"]
sourceHash: "6a6e5ea314914f03"
machineTranslated: true
---

## Context

I only wanted an AI to take something away from me once I had seen how well it judged. On 9 December, when I reviewed the shortlist, I rejected all the new entries, about half for reasons that klarflux already knew. I keep a list of my no-gos there, for example a lot of travel or too many days in the office, and since 7 December there had been a check that compares the must-have criteria of a job advert with that list. But it deliberately ran in shadow mode: it wrote down its results without changing the shortlist. It is like driving school with a dual brake: the pupil drives, but the instructor can brake at any time, and you only drive on your own once you have shown that you can do it.

## Approach

The check is in two parts. A small language model reads only facts from the advert, such as the amount of travel or the place of work, and it does not see my no-gos at all. The comparison is then done by normal code, in a way that is understandable and testable.

In shadow mode, we compared each result with my earlier decisions. The most important figure was: how often does the check report a conflict for a job I had kept? In both runs, the answer was zero, and only then did I switch the check on.

A second gap concerned adverts from email alerts, for example from LinkedIn, which only have a title, employer and location. If the location says “On site” or “Hybrid”, that is enough for the comparison, and code does it again without a model call. If there is no such hint, the job stays in by default, and if I explicitly wanted to keep a job last time, my decision always wins.

## Outcome

Jobs with a conflict now disappear from the shortlist, but not without a trace: they are listed separately with the reason. I can only trust a shortlist if I can see what it leaves out. The review is shorter, and my attention goes to the jobs where it is worth thinking harder.

The model does not learn from this. I am only measuring whether I can trust its judgement.

**What I take from this:** A shadow mode in which an AI decision is first logged and measured against real human decisions is a safe way to switch it on. Separating LLM extraction from a deterministic rule in code makes the decision testable, and the false positive rate is the figure that matters.
