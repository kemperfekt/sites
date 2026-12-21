---
title: "Threat Modeling"
description: "What is threat modelling? A systematic search for possible attack paths in a system before an attacker finds them."
match: ["Threat Modeling", "Bedrohungsmodell", "Bedrohungsmodelle", "Bedrohungsmodellen"]
sourceHash: "5a2aafce0f778ead"
machineTranslated: true
---

Threat modelling goes through a system systematically and asks at every boundary how an attacker might get past it. A common framework is STRIDE: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service and Elevation of Privilege. For each threat, it is noted whether and how it is defended against.

The police offer burglary prevention advice for this. Someone walks around the house once and asks at every door and every window how someone might get in and what is there to stop them.

The result is a threat model that lives with the system. Every new connection or every new service is a new door that belongs in the model.

The picture falls short at one point: a house shows its doors. The boundaries of a system have to be drawn first, which is why threat modelling begins with a data flow diagram.
