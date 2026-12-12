---
title: "Each source knows something different about a job"
description: "How job alerts, ATS interfaces, schema.org data and remote job boards reveal different amounts about a job in klarflux."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
sourceHash: "a5d49efdeaee0736"
machineTranslated: true
---

## Context

A model that only sees “Senior Consultant, Berlin” can only guess. Within a week, four more kinds of sources had been added to klarflux alongside the LinkedIn alerts. What surprised me less was the effort per source than the question of how differently the sources reveal a job.

## Approach

For each source type, we built exactly one reader. The job alerts from LinkedIn or the Federal Employment Agency only provide the title, employer, location and a link, and klarflux does not read the portals themselves because their terms of use forbid it. The job boards of applicant tracking systems (ATS) Ashby, Greenhouse and Lever have official, open interfaces with the full listing. Many career pages list their jobs in a sitemap with structured data according to schema.org, because Google’s jobs search reads exactly that, so a single parser covers many employers. Remote job boards like Himalayas provide text, but also jobs that are only open in the US or in Asia, and klarflux filters those out before saving.

That led to one rule ([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0019-aggregators-and-origins.md)): portals only pass on pointers to jobs; the actual job belongs to the employer. Where possible, klarflux therefore fetches the text from the original.

## Result

Since then, a new employer is just one line in the sheet, because the code exists once per source type and not once per source. By contrast, location remains stubbornly difficult: sometimes it says “Remote”, sometimes “Berlin (onsite)”, sometimes only a country or even five cities, and what counts as office presence still preoccupies us to this day.

**What I take from this:** The quality of an AI assessment depends on the weakest data source, not on the model. Official ATS APIs and structured data according to schema.org (JobPosting) are more reliable than scraping, and one adapter per source type keeps the data integration small.
