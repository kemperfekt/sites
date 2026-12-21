---
title: "How do you find the weak spots in your own system?"
description: "How we created threat models for fruehlux, WuffChat and klarflux using STRIDE, with data flows and trust boundaries, and why open vulnerabilities do not belong in public repositories."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "owasp", "llm", "claude-code", "open-source"]
sourceHash: "1821c2d4a0d4d2a5"
machineTranslated: true
---

## Context

There were security measures in all the projects, but they were scattered around: a table here, an ADR there, a rule in the pipeline somewhere else. It was hardly possible to tell whether anything was missing. On top of that, the repositories for fruehlux, WuffChat and klarflux are public, so anyone can read along.

The police offer burglary prevention advice for homes. Someone walks round the house once, notes every door and window, and asks of each one: how could someone get in here, and what would stop them? That is exactly what a threat model is.

## Approach

First, we agreed on a common standard for all projects. Each model begins with a data flow diagram: where does data flow to, and where does it cross a trust boundary, for example from the internet into the cluster or from the pipeline to AWS? Those are the doors and windows. For each of them, we go through the six categories of STRIDE, a widely used Microsoft method: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. For each threat, we record the risk, the measure and evidence that the measure is actually built.

fruehlux is the base model with 16 data flows and 24 threats. WuffChat builds on that and adds only its own flows, plus the OWASP Top 10 for LLM Applications, which describes typical attacks on language models such as prompt injection. klarflux has moved its previous security page into the new format.

We made a mistake while working: in a public issue, details about an open vulnerability were briefly included. In the advice-centre image, we would have stuck the note about the open cellar window on the front door. Since then, a fixed rule has applied in all repositories: open vulnerabilities are only tracked privately; publicly it says “open risk, tracked privately”. So that the rule is not forgotten, we built it as a hook in Claude Code. It stops any public text containing security terms until I have decided.

## Result

All three projects now have a threat model in the same format, and the open points are listed privately, one issue per risk. We have now closed some of them.

One part of the picture falls short: you do not rebuild a house every week. A software system does, which is why checking the model belongs in every pull request that introduces a trust boundary, a new service or a new access path. The hook is also a simple keyword search. It misses vulnerabilities described in other words, and sometimes it also stops harmless text.

What I take away from this: threat modelling with STRIDE becomes manageable when you work along the trust boundaries of a data flow diagram and back up each measure with evidence. If you develop in public, you also need a fixed path for open vulnerabilities: track them privately, fix them first, then write about them, and have a SECURITY.md that shows others how to report them.
