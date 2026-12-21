---
title: "How do you find the weak spots in your own system?"
description: "How we created threat models for fruehlux, WuffChat and klarflux using STRIDE, with data flows and trust boundaries, and why open vulnerabilities do not belong in public repositories."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "owasp", "llm", "claude-code", "open-source"]
sourceHash: "5649f00626cd8445"
machineTranslated: true
---

## Context

There were security measures in all the projects, but they were scattered: a table here, an {{< g "adr" >}}ADR{{< /g >}} there, a rule in the pipeline somewhere else. It was hardly possible to say whether anything was missing. On top of that, the repositories for fruehlux, WuffChat and klarflux are public, so anyone can read along.

The police offer burglary protection advice for homes. Someone walks round the house once, notes every door and window, and asks of each one: how could someone get in here, and what stops them? That is exactly a {{< g "threat-modeling" >}}threat model{{< /g >}}, or Threat Model in English.

## Approach

First we defined a shared standard for all projects. Every model starts with a data flow diagram: what data flows where, and where does it cross a trust boundary, for example from the internet into the cluster or from the pipeline to AWS? Those are the doors and windows. For each of them, we go through the six STRIDE categories, a widely used Microsoft method: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. For each threat there is the risk, the measure and evidence that the measure is actually built.

fruehlux is the base model with 16 data flows and 24 threats. WuffChat builds on it and only adds its own flows, plus the OWASP Top 10 for LLM Applications, which describes typical attacks on language models such as {{< g "prompt-injection" >}}prompt injection{{< /g >}}. klarflux moved its existing security page into the new format.

We made a mistake while working: in a public issue, details about an open vulnerability were briefly visible. In the burglary-advice picture, we would have pinned the note about the open basement window to the front door. Since then, a fixed rule has applied in all repositories: open vulnerabilities are only tracked privately, and publicly it says “open risk, tracked privately”. To make sure the rule is not forgotten, we built it as a hook in Claude Code. It stops any public text with security terms until I have made a decision.

## Outcome

All three projects now have a threat model in the same format, and the open points are in a private list, one issue per risk. We have already closed some of them.

Because software systems keep changing, checking the model belongs in every pull request that introduces a trust boundary, a new service or a new access path. The hook is a simple keyword search: it misses vulnerabilities described in other words, and it sometimes also stops harmless texts.

What I take from this: threat modelling with STRIDE becomes manageable when you work along the trust boundaries of a data flow diagram and back up every measure with evidence. If you develop in public, you also need a fixed way of dealing with open vulnerabilities: track them privately, fix them first, then write about them, and have a SECURITY.md that shows others how to report them.
