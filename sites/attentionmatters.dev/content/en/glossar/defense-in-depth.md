---
title: "Defense in Depth"
description: "What is defence in depth? A security principle with several independent layers of protection instead of a single one."
match: ["Defense in Depth"]
sourceHash: "a48cdb4ca4aafee0"
machineTranslated: true
---

Defence in depth places several layers of protection behind one another, none of which has to be perfect. What one layer lets through, the next catches. The principle comes from the military and is now standard in IT security.

A castle therefore had a moat, wall, gate and keep. Anyone who crossed the moat was faced with the wall, and anyone who got through the gate was still a long way from the tower.

In AI applications, this includes things like {{< g "rate-limiting" >}}rate limiting{{< /g >}}, checking where requests come from, validating the model output and a hard budget as the final layer. What matters is that the layers fail independently of one another.

There is one point where the comparison falls short: a castle was finished when the wall was up. Protection layers in software age with every change and therefore need tests that check them regularly.
