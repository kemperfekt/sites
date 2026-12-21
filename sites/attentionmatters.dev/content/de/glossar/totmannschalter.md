---
title: "Totmannschalter"
description: "Was ist ein Totmannschalter im Monitoring? Ein Signal, das ausbleibt, wenn die Überwachung selbst ausfällt, und dann Alarm auslöst."
match: ["Totmannschalter"]
---

Ein Totmannschalter löst Alarm aus, wenn ein regelmäßiges Lebenszeichen ausbleibt. Im Monitoring schickt die Überwachung alle paar Minuten ein Signal an einen externen Dienst. Kommt es nicht, meldet der Dienst den Ausfall.

Der Begriff stammt von der Lokomotive. Der Lokführer muss in kurzen Abständen ein Pedal oder einen Knopf bestätigen. Bleibt die Bestätigung aus, bremst der Zug von selbst, weil der Lokführer offenbar nicht mehr handeln kann.

Das löst ein Grundproblem jeder Überwachung: Fällt sie selbst aus, schweigt sie, und Schweigen sieht aus wie ein gesundes System. Der Totmannschalter dreht die Logik um und wertet das Schweigen als Alarm.

An einer Stelle hinkt das Bild: Der Lokführer bestätigt selbst. Im Monitoring muss das Signal aus der Überwachung kommen, sonst meldet sich nur der Server, und die Überwachung darauf kann trotzdem stehen.
