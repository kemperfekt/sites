---
title: "Who tidies up after the agents?"
description: "How an architect agent finds leftovers, contradictions and missing tests that CI does not notice, and why a human decides on every finding."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
sourceHash: "2735531a94f77cb1"
machineTranslated: true
---

## Context

When agents build quickly, things get left behind just as quickly. In my projects, Claude writes most of the code, and CI checks every change. But it only finds what there is a rule for. It does not notice that the code of an experiment is still in the repository after the decision, or that a README describes an outdated state. Taken on their own, these things are harmless. Together, they make a repository unreliable, because the next agent reads them too and takes them to be correct.

## Approach

In a company, internal audit handles cases like this. It does not check every single transaction. It looks at the whole from a distance, writes a report and leaves the decision to management. In our projects, an architect agent takes on this role: it looks for leftovers, contradictions and gaps, and I decide what gets tidied up.

## Result

The very first report found real leftovers. In fruehlux, six architecture decisions were still marked as proposals, although they had already been accepted and implemented. In WuffChat, the code of a finished spike, a short experiment, was still there. We removed it, around 500 lines. The README of this website announced a link to the chat that already existed.

Another finding shows particularly well why a second look is worthwhile. One fixed rule of this website is that its pages load nothing from third-party servers. A script checks this with every change, but there was no test for the script itself. If it had broken, CI would have stayed green. Now tests deliberately build faulty pages and make sure that the check rejects them.

One of the corrections already came out of such a report as a pull request, after I had approved the finding. A fixed check rejects changes to rules, workflows, prompts and dependencies, and a pull request like this does not merge itself. A language model that checks others can be wrong too, so the decision stays with me.

**What I take away from this:** A quality agent does not replace CI, it complements it, just as internal audit complements the day-to-day controls. Anything with a clear rule belongs in a deterministic check, and that check needs a test of its own. For everything that takes judgement, such as outdated documentation or dead code, an agent is a good fit if it reports findings and leaves the decision to a human (human in the loop).
