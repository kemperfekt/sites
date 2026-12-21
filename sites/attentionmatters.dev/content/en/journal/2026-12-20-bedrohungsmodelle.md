---
title: "How do you find the weak spots in your own system?"
description: "How we created threat models for fruehlux, WuffChat and klarflux using STRIDE, with data flows and trust boundaries, and why open vulnerabilities should not belong in public repositories."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "owasp", "llm", "claude-code", "open-source"]
sourceHash: "a62fa0ec14327e1d"
machineTranslated: true
---

## Context

There were security measures in all the projects, but they were scattered: a table here, an {{< g "adr" >}}ADR{{< /g >}} there, a rule in the pipeline somewhere else. It was hardly possible to tell whether anything was missing. On top of that, the repositories for fruehlux, WuffChat and klarflux are public, so anyone can read along.

The police offer burglary protection advice for homes. Someone walks around the house once, notes every door and window, and asks about each one: how could someone get in here, and what would stop them? That is exactly what a {{< g "threat-modeling" >}}threat model{{< /g >}} is.

## Approach

First we agreed a shared standard for all projects. Every model starts with a data flow diagram: which data flows where, and where does it cross a trust boundary, for example from the internet into the cluster or from the pipeline to AWS? Those are the doors and windows. For each one, we go through the six categories of STRIDE, a widely used Microsoft method: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. For each threat we note the risk, the measure, and evidence that the measure is actually in place.

fruehlux is the base model with 16 data flows and 24 threats. WuffChat builds on it and adds only its own flows, plus the OWASP Top 10 for LLM Applications, which describes typical attacks on language models such as {{< g "prompt-injection" >}}Prompt Injection{{< /g >}}. klarflux has moved its existing security page into the new format.

We made a mistake while working on this: in a public issue, details about an open vulnerability were briefly visible. In the burglary advice image, we would have stuck the note about the open cellar window on the front door. Since then, every repository has followed a fixed rule: open vulnerabilities are only tracked privately, and public text says “open risk, tracked privately”. To make sure the rule is not forgotten, we built it into Claude Code as a hook. It stops any public text with security terms until I have decided.

## Result

All three projects now have a threat model in the same format, and the open items are in a private list, one issue per risk. We have already closed some of them.

There is one place where the image falls short: you do not rebuild a house every week. You do with a software system, which is why checking the model belongs in every pull request that introduces a trust boundary, a new service, or a new access path. The hook is also just a simple keyword search. It misses vulnerabilities described in different words, and sometimes it also stops harmless text.

What I take from this: threat modelling with STRIDE becomes manageable when you work along the trust boundaries of a data flow diagram and back every measure with evidence. If you develop in public, you also need a fixed path for open vulnerabilities: track them privately, fix them first, then write about them, and have a SECURITY.md that shows others how to report issues.
