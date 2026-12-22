---
title: "Defense in Depth"
description: "What is defence in depth? A security principle with several independent layers of protection instead of just one."
match: ["Defense in Depth"]
sourceHash: "857f04d6a087feda"
machineTranslated: true
---

Defense in Depth places several layers of protection behind one another, none of which has to be perfect. What one layer lets through, the next one catches. The principle comes from the military and is now standard in IT security.

This is why a castle had a moat, walls, a gate and a keep. Anyone who got over the moat still faced the walls, and anyone who got through the gate was still a long way from the tower.

In AI applications, this includes {{< g "rate-limiting" >}}rate limiting{{< /g >}}, checking where requests come from, validating the model output and a hard budget as the final layer. What matters is that the layers do not all fail for the same reason.
