---
title: "First with the driving instructor, then on my own"
description: "How a no-go filter in klarflux was first measured in shadow mode and then switched on, with LLM extraction and rules in code."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "jobsuche"]
sourceHash: "2246e8fef591ceae"
machineTranslated: true
---

## Context

An AI should only take something away from me once I have seen how well it judges. On 9 December, when reviewing the shortlist, I rejected all new entries, about half of them for reasons that klarflux already knew. There I keep a list of exclusion criteria, my no-gos, and since 7 December there has been a check that compares a job ad’s must-have criteria against them. But it deliberately ran in {{< g "shadow-mode" >}}shadow mode{{< /g >}}: it wrote its results down without changing the shortlist. It is like a learner driver who first rides along next to the driving instructor and says at every junction what they would do. They only get to take the wheel once their answers are right.

## Approach

The check is split in two. A small language model reads only facts from the ad, such as the amount of travel or the place of work, and does not see my no-gos at all. The comparison is then done by normal code, understandable and testable.

In shadow mode, we compared every result with my earlier decisions. The most important number was: how often does the check report a conflict for a role I had kept? In both runs, the answer was zero, and only then did I switch the check on.

A second gap concerned ads from email alerts, such as from LinkedIn, which only have a title, employer and location. If the location says “On-site” or “Hybrid”, that is enough for the comparison, and again code does it without a model call. We checked this rule in a trial run beforehand. If such a hint is missing, the role stays in for now, and if my latest decision was to keep a role, that decision always wins.

## Result

Roles with a conflict now disappear from the shortlist, but not without a trace: they appear in a separate list with the reason. I can only trust a shortlist if I can see what it leaves out. That should make the review shorter, so my attention goes to the roles that are worth thinking about.

The model does not learn from this. What is measured is only whether I can trust the check.

**What I take from this:** A shadow mode in which an AI decision is first logged and measured against real human decisions lowers the risk when switching it on. Separating LLM extraction and a deterministic rule in code makes the decision testable, and the false-positive rate is the key metric.
