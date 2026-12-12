---
title: "Release Candidate 1, und am selben Tag die nächste Lücke"
date: 2026-12-12
draft: false
projects: ["klarflux"]
tags: ["klarflux", "release", "budget", "llm", "jobsuche"]
---

Seit dem 12. Dezember hat klarflux die Version `1.0.0-rc.1`, den ersten Release
Candidate. Das MVP läuft also täglich: Stellen sammeln, grob einschätzen, und im Chat
gehe ich die Shortlist durch und bereite Bewerbungen vor. Am selben Tag hat der
tägliche Lauf gleich zwei Schwachstellen gezeigt, und beide sind noch am selben Tag
behoben worden.

## Kontext

Ein Release Candidate ist ein Stand, den man für fertig hält, und ab dem nur noch
Fehlerbehebungen dazukommen. Vorher musste klarflux noch ein Versprechen aus den
Prinzipien einlösen: Die KI-Kosten haben eine feste Obergrenze. Bisher hatte jeder Schritt
sein eigenes Limit pro Lauf, aber nichts hat den Monat im Blick behalten.

## Vorgehen

Der Budgetdeckel liegt bei 15 Euro im Monat. Vor jedem Lauf summiert klarflux die Kosten
des laufenden Monats, und alle KI-Schritte teilen sich, was davon übrig ist. Ist der
Deckel erreicht, sammelt klarflux weiter Stellen, übernimmt meine Entscheidungen und
schreibt die Shortlist neu, ruft aber kein Modell mehr auf. Ab 80 Prozent zeigt die
Zusammenfassung, wie viel schon verbraucht ist. Danach haben wir die Dokumentation mit
dem Code abgeglichen, das Changelog für das Release zusammengefasst und die Version
gesetzt.

Der tägliche Lauf am 12. Dezember hat dann mehr als die Hälfte der
Passungsantworten verloren. Die Ursache war ein Ausgabelimit: Die Antworten für einen
Stapel von 20 Stellen wurden am Limit abgeschnitten, und eine abgeschnittene Antwort
ließ sich gar nicht mehr lesen, sodass der ganze Stapel als „keine gültige Antwort“
galt. Jetzt hat jede Stelle doppelt so viel Platz in der Antwort, was nichts extra
kostet, weil nur geschriebene Tokens bezahlt werden. Von einer trotzdem abgeschnittenen
Antwort behält klarflux alle vollständigen Einträge vor dem Schnitt, und eine Stelle ohne
gültige Antwort wird beim nächsten Lauf neu bewertet, auch noch am selben Tag.

Die zweite Lücke war älter. Anzeigen aus E-Mail-Alerts, etwa von LinkedIn oder der
Arbeitsagentur, kommen ohne Text, und seit dem vorigen Beitrag gibt es für sie ohne Text
nie mehr ein „passt“. klarflux sucht deshalb jetzt dieselbe Stelle auf der öffentlichen
Jobbörse des Arbeitgebers, bei den Bewerbermanagement-Systemen Greenhouse, Ashby und
Lever, über deren offizielle Schnittstellen. Das passiert rein in Code, ohne
Modellaufruf: Aus dem Arbeitgebernamen werden mögliche Namen der Jobbörse abgeleitet,
und der Titel muss genau einmal passen. Seiten von LinkedIn oder der Arbeitsagentur
liest klarflux dabei nie.

## Ergebnis

klarflux hat einen Release Candidate mit klarem Kostendeckel, und die Bewertung kann
einen verlorenen Stapel nicht mehr stillschweigend als Ergebnis des Tages verbuchen.
Findet klarflux eine Alert-Anzeige auf der Jobbörse des Arbeitgebers, bekommt sie eine
echte Bewertung mit Text statt nur mit Titel, mit einer eigenen Kostengrenze von höchstens
rund 1,80 Euro im Monat. Ehrlich gesagt zeigt der Tag auch, wofür ein Release Candidate
da ist: Der echte Betrieb findet die Fehler, die ein Testsatz nicht findet.
