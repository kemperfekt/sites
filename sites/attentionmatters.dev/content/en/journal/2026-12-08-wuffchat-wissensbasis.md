---
title: "Knowledge moves out of Excel"
description: "How the WuffChat knowledge base moved from Excel into versioned Markdown files, and which Excel trap showed up along the way."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
sourceHash: "21e847ba9635af37"
machineTranslated: true
---

## Context

The knowledge behind WuffChat was meant to become traceable, line by line. In V2, it lived in an Excel file, which a script used to fill a vector database. For V3, it should live as text in the repository, versioned and with visible changes. We were also missing first aid for ten behaviours, that is, concrete advice on what the human can do.

## Approach

We wrote a small script that turns each worksheet into a Markdown file: 20 behaviours, 11 exercises, 17 breed groups with 503 breeds, the four instincts and six general topics, in total about 55,000 to 65,000 tokens.

This exposed a typical Excel trap: group codes such as “1.2” had been stored by Excel as dates. The script converts that back and aborts as soon as a date or an empty field would slip through. For the missing first-aid texts, there were drafts that only use exercises from the same knowledge base. I checked them one by one, approved them on 11 December, and had two of them rewritten after my specialist feedback, for example on staying alone: practise in small steps, never longer than the dog stays calm.

## Result

Since then, the Markdown files have been the only source of knowledge, and every change to them is a pull request with a diff. The format kept both paths of the later spike open: the whole body of knowledge in context, or individual entries for reference. We deliberately left typos in the headings in place, because the content comes from me and the conversion should not change it.

**What I take away from this:** domain knowledge for a language model belongs as text under version control (Knowledge as Code), then every change is a reviewable diff. A conversion should fail fast on unexpected values, rather than quietly passing on false data.
