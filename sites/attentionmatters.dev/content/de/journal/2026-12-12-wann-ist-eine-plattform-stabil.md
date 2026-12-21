---
title: "Wann ist eine Plattform stabil?"
description: "Wie ADR-0029 für fruehlux prüfbare Kriterien für einen Release Candidate festlegt, mit Production Readiness Review und einem SLO von 99 Prozent."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "release", "slo", "betrieb", "adr"]
---

## Kontext

„Stabil“ ist ein Gefühl, solange niemand aufschreibt, was es heißt. Auf fruehlux laufen inzwischen meine Websites und WuffChat, die Anwendungen sind also weiter als der Betrieb darunter. Von neun MVP-Stories waren sechs fertig, offen waren noch Überwachung, {{< g "runbook" >}}Runbook{{< /g >}} und Notfallübung. Mein Ziel geht aber über das MVP hinaus: Die Plattform soll ohne tägliche Pflege laufen und sich nach Störungen selbst wieder in den gewollten Zustand bringen.

## Vorgehen

Wir haben uns zuerst angesehen, wie die Branche das handhabt. Ein {{< g "release-candidate" >}}Release Candidate{{< /g >}} ist eine Version, die man für auslieferbar hält und ab der nur noch Fehlerbehebungen dazukommen. Im Betrieb gibt es dazu den Production Readiness Review, eine Checkliste aus Überwachung, Alarmen, Runbooks, Wiederherstellung und Sicherheit.

Drei Wege standen zur Wahl: den heutigen Stand einfach stabil nennen, einen Release Candidate mit Kriterien und Bewährungszeit oder vorher eine komplette Enterprise-Basis mit signierten Images und zweiter Umgebung. Der erste Weg schied aus, weil der Ausfall vom 11. Dezember im Browser aufgefallen war und nicht durch einen Alarm. Der dritte hätte rund vier Tage und mehr Speicher auf einem Server mit 4 GB gekostet. Also wurde es der mittlere Weg.

Beim Hausbau ist das die Bauabnahme: Eine Liste von Punkten wird abgehakt, und danach beginnt die Gewährleistung, in der sich zeigt, ob das Haus hält. Die Kriterien in ADR-0029 decken drei Bereiche ab. Bei der Nutzung antwortet jede Website mit gültigem Zertifikat, und eine neue Version ist binnen 30 Minuten ohne Handgriff auf dem Cluster. Im Betrieb erfahre ich einen Ausfall innerhalb von 15 Minuten auf dem Handy, ein Neuaufbau bringt alle Seiten binnen einer Stunde zurück, und jeder Alarm hat ein Runbook, das in einer Übung mit absichtlichem Fehler erprobt wurde. Als Service Level Objective gelten 99 Prozent Verfügbarkeit im Monat, von außen gemessen. Das sind gut sieben Stunden Ausfall, was großzügig klingt, aber mit einem einzelnen Server ist mehr nicht seriös zu versprechen.

## Ergebnis

Sind alle Kriterien erfüllt, hakt ein Pull Request sie mit Nachweisen ab, und mein Merge ist die Abnahme. Der Stand bekommt dann die Version `v1.0.0-rc.1`, und bleibt die Plattform 14 Tage ohne blockierenden Vorfall, wird genau dieser Stand zu `v1.0.0`. Die Roadmap von fruehlux hat damit ein klares Ende, und als Nächstes stehen Überwachung und Notfallübung an.

An einer Stelle hinkt das Bild von der Bauabnahme: Ein Haus verändert sich nach dem Einzug kaum. Eine Plattform bekommt jede Woche neue Versionen, deshalb gelten die Kriterien auch nach dem Release weiter.

**Was ich daraus mitnehme:** Release-Kriterien nach dem Muster eines Production Readiness Review machen aus „stabil“ eine prüfbare Aussage. Ein SLO muss zur Architektur passen, und eine Bewährungszeit für den Release Candidate zeigt, ob die Kriterien im Betrieb halten.
