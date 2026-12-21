---
title: "Fast fertig, und am selben Tag die nächste Lücke"
description: "Wie klarflux 1.0.0-rc.1 einen Budgetdeckel für KI-Kosten bekam, und welchen Fehler erst der echte Betrieb gefunden hat."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
---

## Kontext

Der echte Betrieb findet die Fehler, die ein Testsatz nicht findet. Am 12. Dezember bekam klarflux die Version `1.0.0-rc.1`, den ersten {{< g "release-candidate" >}}Release Candidate{{< /g >}}, also einen Stand, den wir für fertig halten und ab dem nur noch Fehlerbehebungen dazukommen. Vorher musste klarflux noch ein Versprechen aus seinen Prinzipien einlösen: Die KI-Kosten haben eine feste Obergrenze. Bis dahin hatte jeder Schritt nur ein eigenes Limit pro Lauf, aber nichts behielt den Monat im Blick.

## Vorgehen

Wir haben einen festen Budgetdeckel pro Monat gebaut, wie ein Haushaltsbuch, das vor jedem Einkauf nachsieht, was vom Monat noch übrig ist. Vor jedem Lauf summiert klarflux die Kosten des laufenden Monats, und alle KI-Schritte teilen sich den Rest. Ist der Deckel erreicht, sammelt klarflux weiter Stellen und übernimmt meine Entscheidungen, ruft aber kein Modell mehr auf. Ab 80 Prozent zeigt die Zusammenfassung den Verbrauch.

Noch am selben Tag verlor der tägliche Lauf mehr als die Hälfte der Passungsantworten. Die Ursache war ein Ausgabelimit: Die Antworten für einen Stapel von 20 Stellen wurden abgeschnitten, und eine abgeschnittene Antwort ließ sich gar nicht mehr lesen. Jetzt hat jede Stelle doppelt so viel Platz, was nichts extra kostet, weil nur geschriebene Tokens bezahlt werden. Von einer trotzdem abgeschnittenen Antwort behält klarflux alle vollständigen Einträge, und der Rest wird beim nächsten Lauf neu bewertet.

Die zweite Lücke war älter. Anzeigen aus E-Mail-Alerts kommen ohne Text und bekommen deshalb nie ein „passt“. klarflux sucht dieselbe Stelle jetzt auf der Jobbörse des Arbeitgebers bei Greenhouse, Ashby und Lever, über deren offizielle Schnittstellen und rein in Code: Aus dem Arbeitgebernamen entstehen mögliche Namen der Jobbörse, und der Titel muss genau einmal passen.

## Ergebnis

klarflux hat einen Release Candidate mit klarem Kostendeckel, und ein verlorener Stapel wird nicht mehr stillschweigend als Ergebnis des Tages verbucht. Findet klarflux eine Alert-Anzeige beim Arbeitgeber, bekommt sie eine echte Bewertung mit Text, mit einer eigenen Kostengrenze.

An einer Stelle hinkt das Bild vom Haushaltsbuch: Ist dort das Geld alle, steht der Einkauf still. klarflux sammelt weiter und holt die Bewertung nach, sobald der neue Monat beginnt.

**Was ich daraus mitnehme:** Ein monatliches Budget über alle LLM-Aufrufe mit sanfter Degradation (Graceful Degradation) ist verlässlicher als Limits pro Schritt. Ausgaben mit festem Token-Limit brauchen ein Parsing, das abgeschnittene Antworten teilweise verwerten kann, und genau solche Fehler zeigt erst der Betrieb eines Release Candidate.
