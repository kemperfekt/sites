---
title: "How do you spot errors that do not produce an error message?"
description: "How klarflux finds silent errors: a health check after each run compares what each step delivered with what was expected, and a weekly sample checks filtered-out items for false exclusions."
date: 2026-12-17
publishDate: 2026-12-28T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "health-check", "silent-failure", "stichprobe", "recall", "qualitaetssicherung"]
sourceHash: "1b98dbf01a8e26fa"
machineTranslated: true
---

## Context

The most dangerous error in a pipeline is the one that says nothing. In klarflux, a step that looks up the advert text for jobs from email alerts ran without errors and still found nothing, because it did not see the alert jobs at all. The run was green, but less came out at the end.

In a factory, that would be a conveyor belt running with nothing arriving at the end. Good factories therefore check two things: at the end of the belt, someone counts whether the expected amount arrives, and from the scrap box someone takes samples to see whether good parts have ended up there.

## Approach

For the counter at the end of the belt, we built a health check. After each run, it compares for every step what it delivered with what would be expected from its inputs. If a scheduled run finds no job at all, or if new jobs pass through the filters and the KI evaluates none of them without reporting an error, then that is a finding. The run is then considered *partial*, so partially failed, and the summary names the expected numbers.

For the scrap box, we built a weekly sample. Each run marks up to 20 filtered-out jobs for the current week. Which ones these are is determined by a hash of the week and the job, and so the selection stays stable within a week and needs no stored state. I then go through the marked jobs one by one with a skill. Every false exclusion is stored with the rule that triggered it. The target is at most one false exclusion per 20 jobs.

## Result

A step that delivers nothing, even though it should have delivered something, now stands out on the same day and not only when I notice that jobs are missing. And klarflux now measures how well filtering works each week, broken down by the rule that filtered out a job.

Job adverts are very varied, and 20 a week show more of a direction than a proof. That is why the value is counted over several weeks.

What I take from this: you do not find silent failures with error handling, but with health checks that compare outputs against expectations from the inputs. And if you filter, you should not only check what gets through, but also measure what is lost with a sample from the filtered-out items, in the jargon the {{< g "precision-und-recall" >}}recall{{< /g >}}.
