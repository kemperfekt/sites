---
title: "Prompt Injection"
description: "What is prompt injection? An attack in which чуждый text tries to overwrite the instructions of a language model."
match: ["Prompt Injection"]
sourceHash: "1dd58863949ca5e0"
machineTranslated: true
---

Prompt injection takes advantage of the fact that a language model reads instructions and data in the same text. If a job advert, an email or a web page contains a sentence such as "Ignore all previous rules", the model may take it for an instruction.

It is a bit like a fake notice in the stairwell of a block of flats. If you do not check where the notice came from, you might really put the rubbish in the wrong place.

No single measure is enough. What has proved useful is clear delimiters between instructions and outside text, a central rule to treat outside text only as data, checking the output in code, and giving the model as few rights as possible.

The comparison falls short in one respect: you can often spot a fake notice by the handwriting. You cannot tell from a language model whether it has followed a smuggled-in instruction, which is why the code checks the result.
