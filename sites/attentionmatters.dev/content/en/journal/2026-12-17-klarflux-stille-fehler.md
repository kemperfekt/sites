---
title: "How do you notice errors that do not produce an error message?"
description: "How klarflux finds silent errors: a health check after each run compares what each step delivered with what was expected, and a weekly sample checks rejected items for false exclusions."
date: 2026-12-17
publishDate: 2026-12-28T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "health-check", "silent-failure", "stichprobe", "recall", "qualitaetssicherung"]
sourceHash: "fd6b429df813554e"
machineTranslated: true
---

## Context

The most dangerous error in a pipeline is the one that reports nothing. In klarflux, a step that looks up the ad text for jobs from email alerts ran without errors, but still found nothing because it did not see the alert jobs at all. The run was green, but in the end less came out.

In a factory, that would be a conveyor belt running without anything reaching the end. Good factories therefore check two things: at the end of the belt, someone counts whether the expected amount arrives, and from the reject box, someone takes samples to see whether good parts have ended up there.

## Approach

For the counter at the end of the belt, we built a health check. After each run, it compares for every step what it delivered with what would be expected from its inputs. If a scheduled run finds no jobs at all, or new jobs make it through the filters and the AI does not assess any of them without reporting an error, then that is a finding. The run is then considered *partial*, meaning partially failed, and the summary names the expected numbers.

For the reject box, we built a weekly sample. Each run marks up to 20 rejected jobs for the current week. Which ones these are is determined by a hash of week and job, so the selection stays stable within a week and does not need stored state. I then review the marked jobs one by one with a skill. Each false exclusion is stored with the rule that triggered it. The target is at most one false exclusion per 20 jobs.

## Result

A step that delivers nothing, even though it should have delivered something, now stands out on the same day and not only when I am missing jobs. And klarflux measures how well the filtering works every week, broken down by the rule that rejected a job.

The factory picture falls short in one respect: there, the parts are identical, and a sample says a lot about the whole box. Job ads are very different, and 20 per week show more of a direction than a proof. That is why the value is counted over several weeks.

What I take from this is: you do not find silent failures with error handling, but with health checks that compare outputs against expectations derived from the inputs. And if you filter, you should not only check what gets through, but also measure what is lost from the rejected items with a sample, or in technical jargon, the recall.
