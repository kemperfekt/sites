---
title: "Totmannschalter"
description: "Was ist ein Totmannschalter im Monitoring? Ein regelmäßiges Signal, dessen Ausbleiben Alarm auslöst, wenn die Überwachung selbst ausfällt."
match: ["Totmannschalter"]
---

Ein Totmannschalter löst Alarm aus, wenn ein regelmäßiges Lebenszeichen ausbleibt. Im Monitoring schickt die Überwachung alle paar Minuten ein Signal an einen externen Dienst. Kommt es nicht, meldet der Dienst den Ausfall.

Der Begriff stammt von der Lokomotive. Der Lokführer muss in kurzen Abständen ein Pedal oder einen Knopf betätigen. Bleibt die Bestätigung aus, bremst der Zug von selbst, weil der Lokführer offenbar nicht mehr handeln kann.

Das löst ein Grundproblem jeder Überwachung: Fällt sie selbst aus, schweigt sie, und Schweigen sieht aus wie ein gesundes System. Der Totmannschalter dreht die Logik um und wertet das Schweigen als Alarm.

Wichtig ist, dass das Signal aus der Überwachung selbst kommt. Meldet sich nur der Server, kann die Überwachung darauf trotzdem stehen.
