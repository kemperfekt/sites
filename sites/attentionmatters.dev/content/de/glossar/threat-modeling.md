---
title: "Threat Modeling"
description: "Was ist Threat Modeling? Eine systematische Suche nach möglichen Angriffswegen in einem System, bevor ein Angreifer sie findet."
match: ["Threat Modeling", "Bedrohungsmodell", "Bedrohungsmodelle", "Bedrohungsmodellen"]
---

Threat Modeling geht ein System systematisch durch und fragt an jeder Grenze, wie ein Angreifer sie überwinden könnte. Ein verbreitetes Raster ist STRIDE: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service und Elevation of Privilege. Für jede Bedrohung wird festgehalten, ob und wie sie abgewehrt ist.

Die Polizei bietet dafür eine Einbruchschutzberatung an. Jemand geht einmal ums Haus und fragt an jeder Tür und jedem Fenster, wie man hineinkäme und was es dagegen gibt.

Das Ergebnis ist ein Bedrohungsmodell, das mit dem System lebt. Jede neue Verbindung oder jeder neue Dienst ist eine neue Tür, die in das Modell gehört.

An einer Stelle hinkt das Bild: Ein Haus zeigt seine Türen. Die Grenzen eines Systems muss man erst zeichnen, deshalb beginnt Threat Modeling mit einem Diagramm der Datenflüsse.
