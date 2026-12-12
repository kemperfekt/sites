---
title: "Wann ist eine Plattform stabil?"
date: 2026-12-12
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
---

Auf fruehlux laufen inzwischen meine Websites und WuffChat, die Anwendungen sind also
weiter als der Betrieb der Plattform darunter. Bevor ich sie stabil nenne, wollte ich
festlegen, was das eigentlich heißt. Das steht jetzt in ADR-0029, als Kriterien für
einen ersten Release Candidate.

## Kontext

Von den neun Stories des MVP waren sechs fertig und eine praktisch fertig. Offen waren
noch die Überwachung und ein Runbook mit einer Notfallübung. Mein Ziel geht aber über das
MVP hinaus: Die Plattform soll ohne Einschränkung nutzbar sein, ohne tägliche Pflege
laufen und sich nach Störungen wieder in den gewollten Zustand bringen. Dafür brauchte es
einen Namen, prüfbare Kriterien und einen Schritt, mit dem dieser Zustand offiziell
erreicht ist, damit „stabil“ keine Frage des Gefühls bleibt.

## Vorgehen

Wir haben uns zuerst angesehen, wie das in der Softwareentwicklung üblicherweise läuft.
Ein MVP beweist eine Idee mit bekannten Lücken, in Alpha und Beta ändern sich Funktionen
noch, und ein Release Candidate ist eine Version, die man für auslieferbar hält: Ab da
kommen nur noch Fehlerbehebungen dazu, und wenn in einer Testphase nichts Blockierendes
auftaucht, wird genau dieser Stand zum Release. Im Betrieb kennt man dazu den Production
Readiness Review, eine Checkliste aus Überwachung, Alarmen, Runbooks, Wiederherstellung,
Sicherheit und Kapazität, bevor etwas live geht.

Drei Wege standen zur Wahl: den heutigen Stand einfach stabil nennen, einen Release
Candidate mit Kriterien und Bewährungszeit, oder vorher noch eine komplette
Enterprise-Basis mit signierten Images und einer zweiten Umgebung. Der erste Weg war
ehrlich gesagt keiner, weil der Ausfall vom 11. Dezember im Browser aufgefallen ist und
nicht durch einen Alarm. Der dritte hätte rund vier Tage mehr gekostet und mehr
Speicher auf einem Server mit 4 GB. Also ist es der mittlere Weg geworden.

Die Kriterien sind in drei Gruppen aufgeteilt. Bei der Nutzung geht es darum, dass jede
Website mit gültigem Zertifikat antwortet und eine neue Anwendungsversion innerhalb von
30 Minuten ohne Handgriff auf dem Cluster ist. Beim Betrieb geht es unter anderem darum,
dass ich innerhalb von 15 Minuten auf dem Handy erfahre, wenn etwas ausfällt, dass ein
Neuaufbau ohne kopierte Werte auskommt und alle Seiten innerhalb einer Stunde wieder da
sind, und dass es für jeden Alarm ein Runbook gibt und eine Übung mit einem absichtlich
eingebauten Fehler stattgefunden hat. Als Service Level Objective, also als
Verfügbarkeitsziel, stehen 99 Prozent im Monat für jede öffentliche Adresse, von außen
gemessen. Das sind gut sieben Stunden Ausfall im Monat, was nach wenig klingt, aber mit
einem einzelnen Server ist mehr nicht seriös zu versprechen. Bei Sicherheit und Kosten
geht es darum, dass es keine offenen kritischen Befunde gibt, die Kosten unter den
Grenzen bleiben und Schlüssel einmal tatsächlich ausgetauscht wurden.

## Ergebnis

Wenn alle Kriterien erfüllt sind, hakt ein Pull Request sie mit Nachweisen ab, also mit
Links zu Läufen, Alarmen und dem Protokoll der Übung, und mein Merge ist die Abnahme.
Dann bekommt der Stand die Version `v1.0.0-rc.1`, und 14 Tage lang kommen nur noch
Fehlerbehebungen dazu. Bleibt die Plattform in dieser Zeit ohne blockierenden Vorfall,
wird genau dieser Stand zu `v1.0.0`, sonst gibt es einen zweiten Kandidaten mit neuer
Frist. Die Anwendungen auf der Plattform entscheiden dabei über ihre eigenen Releases.
Für fruehlux heißt das: Die Roadmap hat jetzt ein klares Ende, und als Nächstes stehen
die Überwachung und die Notfallübung an.
