---
title: "GitOps"
description: "Was ist GitOps? Ein Betriebsmodell, bei dem Git den gewünschten Zustand der Plattform festlegt und ein Werkzeug ihn herstellt."
match: ["GitOps"]
---

Bei GitOps beschreibt ein Git-Repository, wie die Plattform aussehen soll: welche Anwendungen in welcher Version mit welcher Konfiguration laufen. Ein Werkzeug im Cluster vergleicht diesen Soll-Zustand laufend mit dem Ist-Zustand und gleicht Abweichungen aus.

Das funktioniert wie ein Thermostat. Ich stelle die Wunschtemperatur ein, und die Heizung regelt so lange nach, bis sie erreicht ist. Wer das Fenster öffnet, ändert nichts an der Einstellung, nur am Aufwand der Heizung.

Änderungen werden über Git nachvollziehbar und können vorab geprüft werden. Einen früheren Sollzustand kann ich über einen Commit wiederherstellen. Abweichungen werden für die Ressourcen korrigiert, die das GitOps-Werkzeug verwaltet.
