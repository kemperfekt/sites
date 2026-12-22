---
title: "LLM-as-a-Judge"
description: "What is LLM-as-a-Judge? A process in which a language model evaluates the answers of another one according to fixed criteria."
match: ["LLM-as-a-Judge"]
sourceHash: "9b7ce44db7c4f8a3"
machineTranslated: true
---

In LLM-as-a-Judge, a language model evaluates the answers of another one. It is given the task, the answer and a list of criteria, and decides for each criterion whether it is met, with reasons.

This is similar to judges in gymnastics. They do not score by instinct, but according to a rulebook, and each deviation costs a set deduction.

The advantage is scale: many criteria can be checked in a short time, which would take very long by hand. The drawback is that the evaluator can also be wrong, too strict or too lenient. That is why sample checks by a person are part of it.

A language model as an evaluator reads the criteria literally, so unclear criteria lead to incorrect deductions.
