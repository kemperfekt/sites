---
title: "LLM-as-a-Judge"
description: "What is LLM-as-a-Judge? A method in which a language model assesses the answers of another one against fixed criteria."
match: ["LLM-as-a-Judge"]
sourceHash: "f6f0a0c1a05ce891"
machineTranslated: true
---

With LLM-as-a-Judge, one language model assesses the answers of another. It is given the answer and a list of criteria, and decides for each criterion whether it is met, with a justification.

This is similar to judges in gymnastics. They do not score by instinct, but according to a rulebook, and every deviation costs a set deduction.

The advantage is scale: hundreds of criteria can be checked in minutes, which would take days by hand. The downside is that the evaluator can also be wrong, too strict or too lenient. That is why sample checks by a human are part of it.

There is one point where the analogy falls short: judges know their rulebook by heart. A language model as an evaluator reads the criteria literally, and unclear criteria lead to wrong deductions.
