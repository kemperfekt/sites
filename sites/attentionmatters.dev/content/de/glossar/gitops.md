---
title: "GitOps"
description: "Was ist GitOps? Ein Betriebsmodell, bei dem Git den gewünschten Zustand der Plattform festlegt und ein Werkzeug ihn herstellt."
match: ["GitOps"]
---

Bei GitOps beschreibt ein Git-Repository, wie die Plattform aussehen soll: welche Anwendungen in welcher Version mit welcher Konfiguration laufen. Ein Werkzeug im Cluster vergleicht diesen Soll-Zustand laufend mit dem Ist-Zustand und gleicht Abweichungen aus.

Das funktioniert wie ein Thermostat. Ich stelle die Wunschtemperatur ein, und die Heizung regelt so lange nach, bis sie erreicht ist. Wer das Fenster öffnet, ändert nichts an der Einstellung, nur am Aufwand der Heizung.

Daraus folgen drei Vorteile: Jede Änderung ist ein Commit mit Autor und Review, ein Rollback ist ein Revert, und manuelle Eingriffe werden automatisch zurückgedreht.

An einer Stelle hinkt das Bild: Ein Thermostat kennt nur einen Wert. Git beschreibt die ganze Plattform, und in fruehlux übernimmt {{< g "flux" >}}Flux{{< /g >}} die Rolle des Reglers.
