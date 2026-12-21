---
title: "Knowledge moves out of Excel"
description: "How WuffChat’s knowledge base moved from Excel into versioned Markdown files, and the Excel trap that turned up along the way."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "wissensbasis", "markdown", "versionierung"]
sourceHash: "e889ae16385bfb2a"
machineTranslated: true
---

## Context

The knowledge behind WuffChat was meant to become traceable, line by line. In V2 it lived in an Excel file, from which a script filled a vector database. For V3 it was to live as text in the repository, versioned and with visible changes. As with any move, it was the chance to pick up every single piece once. We were also missing first aid for ten behaviours, that is, concrete advice on what the person can do.

## Approach

We wrote a small script that turns each worksheet into a Markdown file: 20 behaviours, 11 exercises, 17 breed groups with 503 breeds, the four instincts and six general topics, roughly 55,000 to 65,000 tokens in total.

That revealed a typical Excel trap, rather like a box with the wrong label: group codes such as “1.2” had been stored by Excel as a date. The script turns that back and stops as soon as another date or an empty field would slip through. For the missing first aid texts there were drafts that only use exercises from the same knowledge base. I checked them one by one, approved them on 11 December, and had two of them rewritten after my specialist feedback, for example on being left alone: practise in small steps, never longer than the dog stays calm.

## Result

Since then, the Markdown files have been the sole source of knowledge, and every change to them is a pull request with a diff. The format kept both paths of the later spike open: the whole body of knowledge in context, or individual entries to look things up. We deliberately left typos in the headings in place, because the content comes from me and the conversion should not change it.

At one point the move metaphor falls short: a move is over at some point. Here it has a lasting consequence, because every future change to the knowledge is now a pull request with a diff.

**What I take from this:** specialist knowledge for a language model belongs as text under version control (Knowledge as Code), then every change is a reviewable diff. A conversion should fail fast on unexpected values, rather than silently passing on false data.
