---
title: "Kubernetes"
description: "Was ist Kubernetes? Eine Plattform, die Container auf Servern verteilt, startet, überwacht und bei Ausfällen neu startet."
match: ["Kubernetes"]
---

Kubernetes betreibt Anwendungen in Containern. Man beschreibt, was laufen soll, etwa zwei Instanzen einer Website mit bestimmten Ressourcen, und Kubernetes sorgt dafür, dass es so bleibt: Es startet abgestürzte Container neu, verteilt Last und rollt neue Versionen schrittweise aus.

Man kann es sich wie einen Hafenmeister vorstellen. Er entscheidet, welcher Container auf welches Schiff kommt, und wenn einer über Bord geht, bestellt er Ersatz. Die Reederei sagt nur, was ankommen soll.

Für kleine Umgebungen gibt es schlanke Distributionen wie k3s, die mit wenig Speicher auskommen und trotzdem die gleiche Schnittstelle bieten.

An einer Stelle hinkt das Bild: Ein Hafenmeister arbeitet mit vielen Schiffen. fruehlux läuft auf einem einzelnen Server, und gegen dessen Ausfall hilft nur der schnelle Neuaufbau aus Code.
