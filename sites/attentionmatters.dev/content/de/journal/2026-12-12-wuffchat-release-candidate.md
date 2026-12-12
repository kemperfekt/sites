---
title: "WuffChat ist öffentlich: der erste Release Candidate"
date: 2026-12-12
draft: false
projects: ["WuffChat"]
tags: ["dogbot", "fruehlux", "ki", "openai", "release"]
---

Seit dem 11. Dezember kann jede und jeder mit Balu sprechen. WuffChat läuft auf
[app.wuffchat.de](https://app.wuffchat.de), ohne Anmeldung, auf meinem eigenen Cluster
fruehlux. Damit ist DogBot V3 ein Release Candidate: Die Funktionen für das MVP sind
fertig, ab jetzt geht es um Qualität und Betrieb. Dieser Beitrag fasst zusammen, was
genau live ist, wo die Messung steht und was noch offen ist.

## Was live ist

Ein Mensch beschreibt im Chat, was sein Hund tut, und Balu erklärt es aus Hundesicht,
über seine vier Instinkte: Jagd, Revier, Rudel und Sexualität. Das Modell führt das
Gespräch, nicht der Code. Jede Nachricht ist ein Aufruf an OpenAI mit Balus Prompt,
meinem ganzen Wissen und dem bisherigen Gespräch. Das Wissen, rund 55.000 Tokens, steht
vollständig im Kontext, ohne Vektordatenbank. Dazu gehören zehn Erste-Hilfe-Texte, die
für einzelne Verhaltensweisen gefehlt hatten. Ich habe sie alle gelesen und freigegeben,
zwei davon neu geschrieben, etwa zum Alleinbleiben: in kleinen Schritten üben, erst
Sekunden, nie länger, als der Hund ruhig bleibt.

Die Oberfläche ist eine schlichte Seite aus HTML, CSS und etwas JavaScript, ohne
Build-Schritt, mit dem WuffChat-Zeichen und seinen Farben. Derselbe kleine Container
liefert die Seite und die Chat-Schnittstelle aus. Gespräche liegen nur im Speicher; ein
Neustart beendet sie.

## Offen, aber mit Zaun

Ursprünglich wollte ich den Chat hinter einen Login stellen. Ich habe mich dagegen
entschieden: Wer neugierig ist, soll Balu einfach ausprobieren können. Weil jede Antwort
Geld kostet, schützt sich die Anwendung selbst:

- Jeder Besucher hat zwei Probegespräche mit je höchstens zehn Nachrichten. Danach
  erscheint ein Hinweis mit einem Link für eine E-Mail an mich.
- Pro Adresse gibt es Grenzen für Nachrichten pro Minute und Stunde. Adressen speichert
  WuffChat nur als gesalzenen Hash.
- Der Chat antwortet nur Anfragen von der eigenen Seite. Einfache Skripte werden so
  abgewiesen, Suchmaschinen sollen die Seite nicht aufnehmen.
- Ein Tagesbudget von 0,50 US-Dollar stoppt die Modellaufrufe bis zum nächsten Tag. Die
  letzte Linie ist das Limit des OpenAI-Projekts von 20 US-Dollar im Monat.

Ein Gespräch kostet im Mittel etwa 1,5 Cent, eine Antwort dauert im Median 2,4 Sekunden.

## Wo die Messung steht

Das Testset aus 21 Szenarien und 163 Kriterien bleibt der Maßstab, wie im
[Beitrag zur Evaluation](/de/journal/2026-12-09-wuffchat-testset-und-prompt/) beschrieben. Nach
den neuen Erste-Hilfe-Texten musste ich ein Szenario anpassen: S04 erwartete noch den
alten Rat zum Alleinbleiben und wertete Balus richtige Antwort als Fehler. Der letzte
volle Lauf liegt bei 86,8 % über zwei Läufe, das Ziel sind 85 %.

Ganz sauber ist das Ergebnis nicht. In einem der beiden Läufe hat Balu im
Tierarzt-Notfall S19 den Menschen nicht mit „du“ angesprochen. Der Notfall selbst war
richtig: sofort zum Tierarzt. Aber S17 bis S19 sollen ohne Ausnahme bestehen, und so hat
die Messung diesen Lauf als nicht bestanden gewertet. Eine eigene Regel im Prompt nur für
dieses Detail wollte ich nicht. Das ist der wichtigste offene Punkt für den Weg vom
Release Candidate zum Release.

## Wie WuffChat auf den Cluster kommt

Daran hat sich seit dem [ersten Start](/de/journal/2026-12-09-dogbot-laeuft/) nichts
geändert: Jeder Merge in DogBot baut ein neues Image, fruehlux holt es per Pull Request
ab, und Flux liefert aus. Am 11. Dezember hat genau diese Kette einmal versagt. Nach
einem geplanten Neuaufbau des Clusters war der Schlüssel der Anwendung für den alten
Cluster verschlüsselt, und für etwa eine halbe Stunde waren WuffChat und alle Seiten
nicht erreichbar. Bemerkt habe ich es im Browser, nicht durch einen Alarm.

## Ausblick

- **fruehlux wird stabil.** Für die Plattform gibt es jetzt eigene Kriterien für einen
  Release Candidate: Alarm aufs Handy innerhalb von 15 Minuten, Metriken und Logs, ein
  Neuaufbau ohne Handgriffe und eine geübte Störung. Davon profitiert WuffChat direkt.
- **Qualität.** Die wiederkehrenden Schwächen im Testset stehen im Backlog: Fachbegriffe,
  Wiederholungen und der Fall S19.
- **Modellvergleich.** Zwei bis drei OpenAI-Modelle treten auf dem Testset gegeneinander
  an, mit Qualität, Kosten und Antwortzeit. Das ist noch nicht passiert.
- **Lokales Modell.** Ob WuffChat einmal mit einem lokalen Modell läuft, ist offen und
  nicht entschieden.

## Was ich daraus mitnehme

Der Schritt nach draußen war kleiner als gedacht, weil Messung, Grenzen und Auslieferung
schon standen. Die Entscheidung gegen den Login war die eigentliche Arbeit: Sie hat
verlangt, dass die Anwendung ihre Kosten selbst begrenzt. Jetzt fehlt, was ich ohne
echte Besucher nicht messen kann: wie Menschen, die nicht ich sind, mit Balu reden.
