---
title: "Each source knows something different about a job"
description: "How job alerts, ATS interfaces, schema.org data and remote job boards reveal different amounts of information about a job in klarflux."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
sourceHash: "7fa7fd87bb8f0618"
machineTranslated: true
---

## Context

A model that only sees “Senior Consultant, Berlin” can only guess. Within a week, four more types of sources had been added to klarflux alongside the LinkedIn alerts. What surprised me less was the effort per source than the question of how differently the sources reveal a job. It is like witnesses to an accident: each saw something different, and the most reliable account comes from the person who was there.

## Approach

For each source type, we built exactly one reader. The job alerts from LinkedIn or the Federal Employment Agency only provide the title, employer, location and a link, and klarflux does not read the portals themselves because their terms of use forbid it. The job boards of applicant tracking systems (ATS) Ashby, Greenhouse and Lever have official, open interfaces with the full listing. Many career pages list their jobs in a sitemap with structured data according to schema.org, because Google’s job search reads exactly that, so one parser can cover many employers. Remote job boards like Himalayas provide text, but also jobs that are only open in the US or in Asia, and klarflux sorts those out before saving.

From that came a rule ([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0019-aggregators-and-origins.md)): portals only pass on clues about jobs; the actual job belongs to the employer. Where possible, klarflux therefore fetches the text from the original source.

## Result

Since then, a new employer has been just one row in the sheet, because there is code once per source type and not once per source. The location, on the other hand, remains stubbornly open: sometimes it says “Remote”, sometimes “Berlin (On site)”, sometimes only a country or even five cities, and what of that means office presence is still occupying us to this day.

**What I take away from this:** the quality of an AI assessment depends on the weakest data source, not on the model. Official ATS APIs and structured data according to schema.org (JobPosting) are more reliable than scraping, and one adapter per source type keeps the data integration small.
