---
title: "Defense in Depth"
description: "Was ist Defense in Depth? Ein Sicherheitsprinzip mit mehreren unabhängigen Schutzschichten statt einer einzigen."
match: ["Defense in Depth"]
---

Defense in Depth legt mehrere Schutzschichten hintereinander, von denen keine perfekt sein muss. Was eine Schicht durchlässt, fängt die nächste. Das Prinzip stammt aus dem Militär und ist heute Standard in der IT-Sicherheit.

Eine Burg hatte deshalb Graben, Mauer, Tor und Bergfried. Wer den Graben überwand, stand vor der Mauer, und wer durch das Tor kam, war noch lange nicht im Turm.

Bei KI-Anwendungen gehören dazu etwa {{< g "rate-limiting" >}}Rate Limiting{{< /g >}}, eine Herkunftsprüfung der Anfragen, die Validierung der Modellausgabe und ein hartes Budget als letzte Schicht. Wichtig ist, dass die Schichten nicht alle aus demselben Grund versagen.
