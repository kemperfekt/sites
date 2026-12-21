---
title: "Release Candidate"
description: "What is a release candidate? A version that is considered ready to ship, after which only bugs are fixed."
match: ["Release Candidate", "Release Candidates"]
sourceHash: "45a0131922185769"
machineTranslated: true
---

A release candidate is a version that the team considers finished. From this point on, no new features are added, only bug fixes. If the build proves itself over a set period, it becomes the stable version.

In theatre, this is called a dress rehearsal. The play is set, costumes and lighting are ready, and now it shows whether everything holds up under real conditions. No one writes new scenes at this stage.

In versioning, the candidate appears in the name, for example `1.0.0-rc.1`. Every bug that turns up leads to a new candidate, until one gets through the trial period.

There is one point where the comparison falls short: after the dress rehearsal, the play stays the same. Software keeps changing after release, and every change has to go back through the {{< g "quality-gate" >}}Quality Gates{{< /g >}}.
