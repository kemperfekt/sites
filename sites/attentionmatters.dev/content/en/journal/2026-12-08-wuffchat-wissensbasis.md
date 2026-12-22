---
title: "The knowledge moves out of Excel"
description: "How WuffChat’s knowledge base moved from Excel into versioned Markdown files, and the Excel trap that showed up along the way."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
sourceHash: "7551a287e6c18eb3"
machineTranslated: true
---

## Context

The knowledge behind WuffChat was meant to become traceable, line by line. In V2 it lived in an Excel file, which a script used to fill a vector database. For V3 it was to live as text in the repository, versioned and with visible changes. As with any move, this was the chance to pick up every piece once. First aid was also missing for ten behaviours, meaning a concrete piece of advice on what the human can do.

## Approach

We wrote a small script that turns each worksheet into a Markdown file: 20 behaviours, 11 exercises, 17 breed groups with 503 breeds, the four instincts and six general topics, altogether about 55,000 to 65,000 tokens.

Along the way we found a typical Excel trap, in a way a wrongly labelled box: group codes such as “1.2” had been saved by Excel as a date. The script turns that back and stops if a date or an empty first-aid field were still to slip through. For the missing first-aid texts, there were drafts that only use exercises from the same knowledge base. 

Addendum from 11 December: I checked the drafts one by one, had two of them rewritten after my feedback as the subject expert, and approved them all. On being left alone, the advice now is, for example: practise in small steps, never longer than the dog stays calm.

## Result

Since then, the Markdown files have counted as the source of the knowledge, and every change to them is a pull request with a diff. The format kept both paths open for the later spike: the whole knowledge in context, or individual entries to look things up. We deliberately left typos in the headings as they were, because the conversion was not meant to change the content.

**What I take from this:** domain knowledge for a language model belongs in text under version control (Knowledge as Code), then every change is a reviewable diff. A conversion should fail fast on unexpected values, instead of quietly passing on incorrect data.
