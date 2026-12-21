---
title: "Only with a driving instructor, then on my own"
description: "How a no-go filter in klarflux was first measured in shadow mode and then switched on, with LLM extraction and rules in code."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "jobsuche"]
sourceHash: "f1e3a00a4f26a496"
machineTranslated: true
---

## Context

I only wanted an AI to take something away from me once I had seen how well it judged. On 9 December, while reviewing the shortlist, I rejected all new entries, about half of them for reasons that klarflux already knew. There, I keep a list of my no-gos, such as lots of travel or too many days in the office, and since 7 December there had been a check that compares the must-have criteria of a job ad against that list. But it deliberately ran in shadow mode: it wrote down its results without changing the shortlist. It is like driving school with dual controls: the learner is driving, but the instructor can brake at any time, and only once someone has shown they can do it do they drive alone.

## Approach

The check has two parts. A small language model reads only facts from the job ad, such as the amount of travel or the place of work, and does not see my no-gos at all. The comparison is then done by normal code, in a way that is traceable and testable.

In shadow mode, we compared every result with my earlier decisions. The most important number was: how often does the check report a conflict for a role I had kept? In both runs, the answer was zero, and only then did I switch the check on.

A second gap concerned jobs from email alerts, such as from LinkedIn, which only include title, employer and location. If the location says “On-site” or “Hybrid”, that is enough for the comparison, and again code does the work without a model call. If such a hint is missing, the role stays in by default, and if I most recently chose to keep a role explicitly, my decision always wins.

## Outcome

Roles with a conflict now disappear from the shortlist, but not without a trace: they appear in a separate list with the reason. I can only trust a shortlist if I can see what it leaves out. The review is shorter, and my attention goes to the roles where it is worth thinking further.

At one point the driving-school comparison falls short: a learner driver improves with every lesson. The model does not learn; all that is measured is whether I can trust its judgement.

**What I take away from this:** a shadow mode in which an AI decision is first logged and measured against real human decisions is a safe way to switch it on. Separating LLM extraction from a deterministic rule in code makes the decision testable, and the false-positive rate is the metric that counts.
