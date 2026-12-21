---
title: "Release Candidate"
description: "Was ist ein Release Candidate? Eine Version, die als auslieferbar gilt und ab der nur noch Fehler behoben werden."
match: ["Release Candidate", "Release Candidates"]
---

Ein Release Candidate ist eine Version, die das Team für fertig hält. Ab diesem Punkt kommen keine neuen Funktionen mehr hinzu, nur noch Fehlerbehebungen. Bewährt sich der Stand für eine festgelegte Zeit, wird er zur stabilen Version.

Im Theater heißt das Generalprobe. Das Stück steht, Kostüme und Licht sind fertig, und jetzt zeigt sich, ob alles unter echten Bedingungen hält. Neue Szenen schreibt in dieser Phase niemand mehr.

In der Versionierung steht der Kandidat im Namen, etwa `1.0.0-rc.1`. Jeder Fehler, der auftaucht, führt zu einem neuen Kandidaten, bis einer die Bewährungszeit übersteht.

An einer Stelle hinkt das Bild: Nach der Generalprobe bleibt das Stück gleich. Software ändert sich nach dem Release weiter, und jede Änderung muss wieder durch die {{< g "quality-gate" >}}Quality Gates{{< /g >}}.
