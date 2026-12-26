---
title: "Each source knows something different about a job"
description: "How job alerts, ATS interfaces, schema.org data and remote job boards reveal different amounts about a role in klarflux."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
sourceHash: "32610b14cf7a94cc"
machineTranslated: true
---

## Context

A model that only sees “Senior Consultant, Berlin” can only guess. Within a week, four more kinds of sources were added to klarflux alongside the LinkedIn alerts. What surprised me less was the effort per source than how much the sources differ in what they reveal about a job. It is like witnesses to an accident: everyone saw something different, and the most reliable account comes from the person who was involved.

## Approach

We built a separate reader for each format. Job alerts from LinkedIn or the Federal Employment Agency only provide a title, employer, location and a link, and klarflux does not read the portals themselves, because their terms of use forbid it. The job boards of applicant tracking systems (ATS) Ashby, Greenhouse and Lever have official, open interfaces with the full listing. Many careers pages list their jobs in a sitemap with structured data according to schema.org, because Google’s job search reads exactly that, so a single parser can cover many employers. Remote job boards such as Himalayas also provide text and can be queried by country.

Behind this is a rule ([ADR-0019](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0019-aggregators-and-origins.md)): portals only distribute leads to jobs; the actual job belongs to the employer. For employers that klarflux observes directly, the text therefore comes from the original. For jobs from alerts, that step is still missing.

## Result

Since then, a new employer is just one row in the sheet, because there is code per format rather than per employer. What remains stubbornly open, though, is the location: sometimes it says “Remote”, sometimes “Berlin (On-site)”, sometimes only a country or even five cities, and what that means for office presence is still not solved.

**What I take from this:** The quality of an AI assessment also depends on the data source, not just the model. Official ATS APIs and structured data according to schema.org (JobPosting) are more reliable than scraping, and one adapter per format keeps the data integration small.
