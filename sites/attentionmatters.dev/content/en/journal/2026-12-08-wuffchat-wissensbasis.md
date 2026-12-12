---
title: "Knowledge moves out of Excel"
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
sourceHash: "756de14513a70c56"
machineTranslated: true
---

## Context

The knowledge behind WuffChat in V2 was stored in an Excel file, which a script used to fill a vector database. For V3, the knowledge was supposed to live in the repository as text that could be versioned and whose changes could be traced. There were also ten behaviours in the file without first aid, so no concrete advice on what the person can do.

## Approach

A small script turns each worksheet into a Markdown file: 20 behaviours, 11 exercises, 17 breed groups with 503 breeds, the four instincts and six general topics, altogether around 55,000 to 65,000 tokens. This exposed a typical Excel trap: group codes like “1.2” had been stored by Excel as dates. The script converts that back and stops if any other date or empty field would slip through. For the ten missing first-aid texts, there were drafts that only use exercises from the same knowledge base. I checked them one by one, approved them on 11 December and had two of them rewritten after my specialist feedback, for example about staying alone: practise in small steps, never longer than the dog stays calm.

## Result

Since then, the Markdown files have been the source of the knowledge, and every change to them is a pull request with a diff. The format kept both options of the later spike open, namely the whole body of knowledge in context or individual entries for reference. We deliberately did not correct typos in the headings, because the content comes from me and should not be altered by the conversion.
