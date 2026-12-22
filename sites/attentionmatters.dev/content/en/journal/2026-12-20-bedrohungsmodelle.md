---
title: "How do you find the weak spots in your own system?"
description: "How we created threat models for fruehlux, WuffChat and klarflux using STRIDE, with data flows and trust boundaries, and why open vulnerabilities do not belong in public repositories."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "owasp", "llm", "claude-code", "open-source"]
sourceHash: "63bc60f7d5b00720"
machineTranslated: true
---

## Context

There were security measures in all projects, but they were scattered around: a table here, an {{< g "adr" >}}ADR{{< /g >}} there, a rule in the pipeline somewhere else. So it was hard to tell whether anything was missing. On top of that, the repositories for fruehlux, WuffChat and klarflux are public, and anyone can read along.

The police offer home security advice for flats and houses. Someone walks around the building once, notes every door and window, and asks of each one: how could someone get in here, and what keeps them out? That is exactly what a {{< g "threat-modeling" >}}threat model{{< /g >}} is.

## Approach

First we defined a shared standard for all projects. Each model starts with a data flow diagram: what data flows where, and where does it cross a trust boundary, for example from the internet into the cluster or from the pipeline to AWS? Those are the doors and windows. For each of them, we go through the six categories of STRIDE, a widely used Microsoft method: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. For each threat there is the risk, and for each measure that has been built there is evidence that it really exists.

fruehlux is the base model, with 16 data flows and more than 20 threats. WuffChat builds on that and adds only its own flows, as well as the OWASP Top 10 for LLM Applications, which describe typical attacks on language models such as {{< g "prompt-injection" >}}Prompt Injection{{< /g >}}. klarflux has moved its existing security page into the new format.

We made a mistake during the work: in a public issue, details of an open vulnerability were briefly visible. That is as if we had pinned the note about the open cellar window to the front door. Since then, a fixed rule has applied in all repositories: open vulnerabilities are tracked privately only, and publicly it says “open risk, tracked privately”. To make sure the rule is not forgotten, we built it as a hook in Claude Code. It stops public texts with security terms until I have decided.

## Result

All three projects now have a threat model in the same format, and we track the open issues separately and privately.

Because software changes all the time, checking the model belongs in every pull request that changes a trust boundary or introduces a new service or access path. The hook is a simple keyword search: it misses vulnerabilities described in other words, and sometimes stops harmless texts too.

**What I take away from this:** Threat modelling with STRIDE becomes manageable when you work along the trust boundaries of a data flow diagram and back up each measure with evidence. If you develop in public, you also need a fixed process for open vulnerabilities: track them privately, fix them first, then write about them, and keep a SECURITY.md that shows others how to report issues.
