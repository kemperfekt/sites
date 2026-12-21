---
title: "Wie bemerkt man Fehler, die keine Fehlermeldung erzeugen?"
description: "Wie klarflux stille Fehler findet: ein Health Check nach jedem Lauf vergleicht, was jeder Schritt geliefert hat, mit dem, was zu erwarten war, und eine wöchentliche Stichprobe prüft aussortierte Stellen auf falsche Ausschlüsse."
date: 2026-12-17
publishDate: 2026-12-28T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "health-check", "silent-failure", "stichprobe", "recall", "qualitaetssicherung"]
---

## Kontext

Der gefährlichste Fehler in einer Pipeline ist der, der nichts meldet. Bei klarflux lief ein Schritt, der für Stellen aus E-Mail-Alerts den Anzeigentext nachschlägt, ohne Fehler durch und fand trotzdem nichts, weil er die Alert-Stellen gar nicht sah. Der Lauf war grün, nur kam am Ende weniger heraus.

In einer Fabrik wäre das ein Fließband, das läuft, ohne dass etwas am Ende ankommt. Gute Fabriken prüfen deshalb zweierlei: Am Ende des Bands zählt jemand, ob die erwartete Menge ankommt, und aus der Ausschusskiste zieht jemand Stichproben, ob dort gute Teile liegen.

## Vorgehen

Für den Zähler am Bandende haben wir einen Health Check gebaut. Nach jedem Lauf vergleicht er für jeden Schritt, was dieser geliefert hat, mit dem, was nach seinen Eingaben zu erwarten war. Findet ein geplanter Lauf gar keine Stelle, oder kommen neue Stellen durch die Filter und die KI bewertet keine davon, ohne einen Fehler zu melden, dann ist das ein Befund. Der Lauf gilt dann als *partial*, also teilweise fehlgeschlagen, und die Zusammenfassung nennt die erwarteten Zahlen.

Für die Ausschusskiste haben wir eine wöchentliche Stichprobe gebaut. Jeder Lauf markiert bis zu 20 aussortierte Stellen für die laufende Woche. Welche das sind, bestimmt ein Hash aus Woche und Stelle, und so bleibt die Auswahl innerhalb einer Woche stabil und braucht keinen gespeicherten Zustand. Die markierten Stellen gehe ich dann mit einem Skill nacheinander durch. Jeder falsche Ausschluss wird mit der Regel gespeichert, die ihn ausgelöst hat. Als Ziel gilt höchstens ein falscher Ausschluss pro 20 Stellen.

## Ergebnis

Ein Schritt, der nichts liefert, obwohl er etwas hätte liefern sollen, fällt jetzt am selben Tag auf und nicht erst, wenn mir Stellen fehlen. Und wie gut das Aussortieren ist, misst klarflux jede Woche, aufgeschlüsselt nach der Regel, die eine Stelle aussortiert hat.

An einer Stelle hinkt das Bild von der Fabrik: Dort sind die Teile gleich, und eine Stichprobe sagt viel über die ganze Kiste. Stellenanzeigen sind sehr verschieden, und 20 pro Woche zeigen eher eine Richtung als einen Beweis. Deshalb zählt der Wert über mehrere Wochen.

Was ich daraus mitnehme: Silent Failures findet man nicht mit Fehlerbehandlung, sondern mit Health Checks, die Ausgaben gegen Erwartungen aus den Eingaben prüfen. Und wer filtert, sollte nicht nur prüfen, was durchkommt, sondern mit einer Stichprobe aus dem Aussortierten auch messen, was verloren geht, im Fachjargon den {{< g "precision-und-recall" >}}Recall{{< /g >}}.
