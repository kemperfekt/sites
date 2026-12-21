---
title: "Wer überwacht die Überwachung?"
description: "Wie wir das Monitoring von fruehlux vom Cluster getrennt haben: Prometheus, Grafana und Loki auf separater Infrastruktur, Metriken per Push über Tailscale und ein Dead Man's Switch (Totmannschalter) bei healthchecks.io."
date: 2026-12-20
publishDate: 2026-12-22T00:00:00+01:00
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "monitoring", "observability", "prometheus", "grafana", "alerting", "dead-mans-switch"]
---

## Kontext

Ein Monitoring, das auf dem Server läuft, den es überwacht, fällt mit ihm aus. Das ist wie eine Alarmanlage am selben Stromkreis wie das Haus: Fällt der Strom aus, bleibt auch die Sirene stumm.

Genau so war es bei fruehlux zuerst geplant: Prometheus, Grafana und Loki, die üblichen Werkzeuge für Metriken, Dashboards und Logs, sollten im Cluster laufen, neben den Apps. Deshalb habe ich entschieden, das Monitoring auf separater Infrastruktur zu betreiben (ADR-0034). Sie ist jetzt die Leitstelle, bei der die Alarmanlage aufgeschaltet ist.

## Vorgehen

Eine Leitstelle außerhalb muss trotzdem erfahren, was im Haus passiert. Fährt ein Wachmann regelmäßig vorbei und schaut nach, braucht das Haus eine Tür, die für ihn offen steht. Meldet dagegen die Anlage im Haus von sich aus an die Leitstelle, bleiben alle Türen zu. Im Monitoring heißt das Pull oder Push, und wir haben uns für Push entschieden. Grafana Alloy, ein kleiner Agent im Cluster, sammelt Metriken und Logs ein und schickt sie per Remote Write über Tailscale, ein privates Netz zwischen den Rechnern, an die Monitoring-Infrastruktur. Am Server ist dadurch kein neuer Port offen, und nach einem Neuaufbau des Clusters muss dort nichts geändert werden. Ist die Gegenstelle kurz weg, puffert Alloy die Daten und liefert sie nach.

Damit war die Ausgangsfrage allerdings nur verschoben: Wer merkt es, wenn die Leitstelle selbst ausfällt? Ein Alarm, der nie gesendet wird, fällt niemandem auf. Die Antwort kommt aus der Bahn, vom {{< g "totmannschalter" >}}Totmannschalter{{< /g >}} des Lokführers, und heißt im Monitoring Dead Man's Switch. Nicht ein Alarm löst die Meldung aus, sondern ein fehlendes Lebenszeichen. Grafana schickt alle fünf Minuten einen Heartbeat an healthchecks.io, einen Dienst außerhalb meiner Infrastruktur. Bleibt er zehn Minuten aus, weil der Monitoring-Server, seine Internetverbindung, Prometheus oder Grafana ausfallen, schlägt healthchecks.io selbst Alarm.

An einer Stelle hinkt das Bild von der Leitstelle: Dort prüfen Menschen, ob ein Alarm echt ist. Bei uns ist das vorher festgelegt: Jede Alarmregel steht als Code im Repository.

## Ergebnis

Seit dem 20. Dezember läuft das Monitoring getrennt vom Cluster. Fällt der Server aus, läuft die Überwachung weiter und meldet es per Push-Nachricht auf mein Handy. Fällt die Überwachung aus, meldet es der Totmannschalter.

Ganz umsonst ist das nicht: Eine zweite Infrastruktur will selbst gewartet werden.

Was ich daraus mitnehme: Monitoring gehört auf getrennte Infrastruktur, sonst fällt es zusammen mit dem aus, was es überwacht. Push statt Pull hält die Angriffsfläche des Servers klein, und ein Dead Man's Switch bei einem externen Dienst beantwortet die Frage, wer die Überwachung überwacht.
