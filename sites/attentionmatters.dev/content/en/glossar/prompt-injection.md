---
title: "Prompt Injection"
description: "What is prompt injection? An attack in which outside text tries to override the instructions of a language model."
match: ["Prompt Injection"]
sourceHash: "bfe13944edf7ba1c"
machineTranslated: true
---

Prompt injection exploits the fact that a language model reads instructions and data in the same text. If a job ad, an email or a website contains a sentence such as “Ignore all previous rules”, the model may take it for an instruction.

It is a bit like a fake notice in the stairwell. If you do not check where the note came from, you might really put the rubbish in the wrong place.

No single measure is enough. What has proved effective are clear boundaries between instructions and outside text, a central rule to treat outside text only as data, checking the output in code, and giving the model as few permissions as possible.

You cannot see whether a language model has followed an injected instruction, so the code checks the result.
