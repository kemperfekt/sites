---
title: "Each source knows something different about a role"
date: 2026-11-30
draft: false
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche"]
sourceHash: "55a8da1eee314c62"
machineTranslated: true
---

Within a week, four more kinds of sources had been added to the LinkedIn alerts. What surprised me was not so much the effort per source, but how differently the sources reveal a role.

## From almost nothing to the full advert

The **job alerts** from LinkedIn or the Federal Employment Agency really only provide four things: title, employer, location and a link, but no advert text. klarflux does not read the portals themselves, because their terms of use forbid it.

The **job boards of applicant tracking systems** Ashby, Greenhouse and Lever have official, open interfaces, and there you get the full advert straight from the employer.

Many **careers pages** list their roles in a sitemap, and often the pages contain structured data according to schema.org, because Google Jobs reads exactly that. This means a single parser covers a very large number of employers.

**Remote job boards** like Himalayas do provide text, but also roles that are only open in the US or in Asia. klarflux now filters those out before they are even saved.

## What this means for assessment

A model that only sees “Senior Consultant, Berlin” can really only guess. With the advert text, on the other hand, it can actually judge. That is why we agreed
([ADR-0019](https://github.com/kemperfekt/klarflux/blob/main/docs/adr/0019-aggregators-and-origins.md)),
that portals only distribute hints about roles and that the role itself belongs to the employer. Where possible, klarflux should therefore fetch the text from the original.

It is similar with location. Sometimes it says “Remote”, sometimes “Berlin (on site)”, sometimes just a country or even five cities. What of that means office presence is, honestly, still something we are dealing with.

## What I take away from this

The code exists once per source type and not per source, so a new employer is just one line in the sheet. That works well. But how well klarflux ultimately judges things depends above all on the sources that reveal the least about a role.
