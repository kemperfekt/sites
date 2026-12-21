---
title: "Each source knows something different about a role"
description: "How job alerts, ATS interfaces, schema.org data and remote job boards reveal different amounts about a role in klarflux."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
sourceHash: "7476888cceaa1906"
machineTranslated: true
---

## Context

A model that only sees “Senior Consultant, Berlin” can only guess. Within a week, four more kinds of sources had been added to klarflux alongside the LinkedIn alerts. What surprised me less was the effort per source than the question of how differently the sources reveal a role. It is like witnesses to an accident: each has seen something different, and the most reliable account comes from the person who was there.

## Approach

For each source type, we built exactly one reader. Job alerts from LinkedIn or the Federal Employment Agency only provide the title, employer, location and a link, and klarflux does not read the portals themselves because their terms of use forbid it. The job boards of applicant tracking systems (ATS) Ashby, Greenhouse and Lever have official, open interfaces with the full listing. Many career pages list their vacancies in a sitemap with structured data according to schema.org, because Google Jobs reads exactly that, so a single parser can cover many employers. Remote job boards such as Himalayas provide text, but also jobs that are only open in the US or in Asia, and klarflux filters these out before saving.

This led to a rule ([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0019-aggregators-and-origins.md)): portals only pass on hints about jobs; the actual job belongs to the employer. Where possible, klarflux therefore fetches the text from the original.

## Result

Since then, a new employer is just one row in the sheet, because there is one piece of code per source type rather than per source. What remains stubbornly open, though, is the location: sometimes it says “Remote”, sometimes “Berlin (On-site)”, sometimes just a country or even five cities, and what of that means office presence has kept us busy to this day.

Here the witness analogy falls short: they often disagree, whereas the sources for a role usually complement each other. That is why klarflux combines them instead of choosing one.

**What I take from this:** The quality of an AI assessment depends on the weakest data source, not on the model. Official ATS APIs and structured data according to schema.org (JobPosting) are more reliable than scraping, and one adapter per source type keeps the data integration small.
