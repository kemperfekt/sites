---
title: "How do you notice errors that do not produce an error message?"
description: "How klarflux finds silent errors: a health check after every run compares what the important steps delivered with what was expected, and a weekly sample checks discarded items for false exclusions."
date: 2026-12-17
publishDate: 2026-12-28T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "health-check", "silent-failure", "stichprobe", "recall", "qualitaetssicherung"]
sourceHash: "c39c5dd688419309"
machineTranslated: true
---

## Context

The most dangerous error in a pipeline is the one that reports nothing. At klarflux, a step that looks up the advert text for jobs from email alerts ran without errors, but still found nothing because it did not see the alert jobs at all. The run was green, but less came out at the end.

In a factory, that would be a conveyor belt running without anything arriving at the end. Good factories therefore check two things: at the end of the belt, someone counts whether the expected quantity arrives, and from the reject bin, someone takes samples to see whether good parts ended up there.

## Approach

For the counter at the end of the belt, we built a health check. After every run, it compares for the important steps what they delivered with what should be expected from the run's inputs. If a planned run finds no job at all, or if new jobs make it through the filters and the AI evaluates none of them without reporting an error, then that is a finding. The run is then considered *partial*, meaning partially failed, and the summary names the expected numbers.

For the reject bin, we built a weekly sample. Each run marks up to 20 discarded jobs for the current week. A hash of the week and the job determines which ones they are, so the selection stays stable within a week and needs no stored state. Claude then goes through the marked jobs with a skill and presents each suspicion to me individually. Every false exclusion is stored with the rule that triggered it. The target is at most one false exclusion per 20 jobs.

## Result

An important step that delivers nothing, even though it should have delivered something, now stands out on the same day rather than only when I notice that jobs are missing. And klarflux measures how well the filtering works every week, broken down by the rule that excluded a job.

Job adverts are very varied, and 20 per week show more of a direction than proof. That is why the figure is counted over several weeks.

**What I take from this:** Silent failures are not found with error handling, but with health checks that compare outputs against expectations from the inputs. And if you filter, you should not only check what gets through, but also measure what is lost with a sample from what was discarded. Only then can {{< g "precision-und recall" >}}recall{{< /g >}} be estimated.
