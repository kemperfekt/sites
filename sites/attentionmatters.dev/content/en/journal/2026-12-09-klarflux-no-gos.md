---
title: "Filtering out what I would reject anyway"
date: 2026-12-09
draft: false
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "jobsuche"]
sourceHash: "d9b01d6d789c46e5"
machineTranslated: true
---

klarflux gives me a shortlist of jobs every day. On 9 December, when I went through it, I rejected all the new entries, and about half for reasons the system already knew about. Since then, klarflux has filtered out such jobs itself, after practising that in the background for two days.

## Context

In klarflux I keep a list of my no-gos, that is, conditions under which I would not accept a job, for example a lot of travel or too many days in the office. Since the post-mortem on 7 December, there has been a check for this that compares the must-have criteria of an advert with these no-gos. But it deliberately ran in shadow mode: it wrote down its results without changing anything in the shortlist. That way I could see how well it judged things before it took anything away from me.

## Approach

The check has two parts. A small language model only reads the facts from the advert, such as the amount of travel or the place of work, and does not see my no-gos at all. The actual comparison is then done by normal code, in a way that is traceable and testable. In shadow mode, every result was compared with my earlier decisions, and the most important figure was: how often does the check report a conflict for a job I had kept? The answer was zero in both runs. Only then did I allow the check to leave shadow mode.

There was also a second gap. Job adverts from email alerts, for example from LinkedIn, have no text, only a title, employer and location, and so the check could never see the place of work. But if the location says “On site” or “Hybrid”, that is enough for the comparison, and once again code does it without a model call. If there is no such hint, nothing is filtered out, so in doubt the job stays in. And if I had explicitly wanted to keep a job last time, my decision always wins.

## Result

Jobs with a conflict now disappear from the shortlist, but not just like that: they appear in a separate list with the reason why they were filtered out. That was important to me, because I can only trust a shortlist if I can see what it leaves out. That makes the review shorter, and my attention goes to the jobs worth thinking about. Shadow mode has proved to be a good pattern for measuring an AI decision first and only then turning it on.
