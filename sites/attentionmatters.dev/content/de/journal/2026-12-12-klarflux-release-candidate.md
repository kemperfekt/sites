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

Der echte Betrieb findet die Fehler, die ein Testsatz nicht findet. Am 12. Dezember bekam klarflux die Version `1.0.0-rc.1`, den ersten {{< g "release-candidate" >}}Release Candidate{{< /g >}}, also einen Stand, den wir für fertig genug halten, um ihn im echten Betrieb zu prüfen. Vorher musste klarflux noch ein Versprechen aus seinen Prinzipien einlösen: Die KI-Kosten haben eine feste Obergrenze. Bis dahin hatte jeder Schritt nur ein eigenes Limit pro Lauf. Den Monat begrenzte allein das Limit beim Anbieter, klarflux selbst kannte ihn nicht.

## Vorgehen

Wir haben einen festen Budgetdeckel pro Monat gebaut, wie ein Haushaltsbuch, das vor jedem Einkauf nachsieht, was vom Monat noch übrig ist. Vor jedem Lauf summiert klarflux die Kosten des laufenden Monats, und alle KI-Schritte teilen sich den Rest. Ist der Deckel erreicht, sammelt klarflux weiter Stellen und übernimmt meine Entscheidungen, ruft aber kein Modell mehr auf. Ab 80 Prozent zeigt die Zusammenfassung den Verbrauch.

Am Morgen desselben Tages hatte der tägliche Lauf mehr als die Hälfte der Passungsantworten verloren. Die Ursache war ein Ausgabelimit: Die Antworten für einen Stapel von 20 Stellen wurden abgeschnitten, und eine abgeschnittene Antwort ließ sich gar nicht mehr lesen. Jetzt hat jede Stelle doppelt so viel Platz, was nichts extra kostet, weil nur geschriebene Tokens bezahlt werden. Von einer trotzdem abgeschnittenen Antwort behält klarflux alle vollständigen Einträge, und der Rest wird beim nächsten Lauf neu bewertet.

Die zweite Lücke war älter. Anzeigen aus E-Mail-Alerts kommen ohne Text und bekommen deshalb nie ein „passt“. Ein neuer Schritt soll dieselbe Stelle auf der Jobbörse des Arbeitgebers bei Greenhouse, Ashby und Lever suchen, über deren offizielle Schnittstellen und rein in Code: Aus dem Arbeitgebernamen entstehen mögliche Namen der Jobbörse, und der Titel muss genau einmal passen.

## Ergebnis

klarflux hat einen Release Candidate mit klarem Kostendeckel, und ein verlorener Stapel wird nicht mehr als Ergebnis des Tages verbucht. Findet der neue Schritt eine Alert-Anzeige beim Arbeitgeber, soll sie eine echte Bewertung mit Text bekommen, mit einer eigenen Kostengrenze. Wie oft das gelingt, müssen die nächsten Läufe zeigen.

**Was ich daraus mitnehme:** Ein monatliches Budget über alle LLM-Aufrufe des Betriebs mit sanfter Degradation (Graceful Degradation) ist verlässlicher als Limits pro Schritt. Ausgaben mit festem Token-Limit brauchen ein Parsing, das abgeschnittene Antworten teilweise verwerten kann, und genau solche Fehler zeigt oft erst der echte Betrieb.
