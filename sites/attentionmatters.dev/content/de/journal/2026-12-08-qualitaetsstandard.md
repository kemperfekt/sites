---
title: "Ein Qualitätsstandard für alle Projekte"
date: 2026-12-08
draft: false
projects: ["Attention Matters"]
tags: ["qualität", "lieferkette", "ci", "adr", "agentic-engineering"]
---

Meine Projekte entstehen alle auf dieselbe Weise, und deshalb sollten sie auch
dieselbe Grundqualität haben. Mit ADR-0016 haben wir dafür eine gemeinsame Basis
festgelegt, die innerhalb von zwei Tagen in allen Repositories angekommen ist.

## Kontext

Bei fruehlux, WuffChat und klarflux setze ich Ziel und Rahmen, entscheide über die
Architektur und beurteile das Ergebnis. Den Code schreibt Claude, und die CI ist die
verbindliche Kontrolle, also die automatischen Prüfungen, die bei jeder Änderung
laufen. Das funktioniert aber eben nur so weit, wie der Rahmen und diese Prüfungen
reichen. Ein Review der drei Repositories Anfang Dezember hat gezeigt, dass der Prozess
eigentlich schon recht ausgereift war, aber vier Lücken hatte.

Erstens standen Qualitätsziele nirgends geschrieben. Performance zum Beispiel war in
keinem Projekt definiert, und ein Agent kann kein Ziel treffen, das nicht dasteht.
Zweitens die Lieferkette: klarflux und WuffChat haben ihre Abhängigkeiten nicht auf
bekannte Schwachstellen geprüft, und fremde GitHub Actions, also die Bausteine der
Pipelines, waren nur über eine Versionsbezeichnung eingebunden, die sich nachträglich
umbiegen lässt. Das ist heikel, wenn Agenten bei grünen Checks selbst mergen. Drittens
gab es Warnsignale für wuchernden Code, etwa Module mit mehr als 300 Zeilen, nur als
Anweisung und nicht als Prüfung. Und viertens waren die Regeln, die Agenten-Sessions
klein und damit günstig halten, nur in klarflux vereinbart.

## Vorgehen

In der ADR haben wir drei Wege verglichen: Jedes Projekt schließt seine Lücken selbst,
ein Template-Repository als kleine Software-Fabrik, oder eine gemeinsame Basis in
fruehlux, zu der jedes Projekt seine eigenen Qualitätsziele schreibt. Ein Template wäre
sauberer gewesen, aber dafür ändern sich die Konventionen noch zu oft, also ist es die
gemeinsame Basis geworden. Sie besteht aus fünf Teilen:

- **Qualitätsziele je Projekt:** drei bis fünf priorisierte Ziele, jedes mit Szenario,
  Messgröße, Schwellenwert und der Stelle, an der es geprüft wird. Ein Ziel ohne
  automatische Prüfung wird ausdrücklich als Lücke markiert, und jeder Pull Request nennt
  die Ziele, die er berührt. Die Ziele unterscheiden sich bewusst: bei der Plattform
  Sicherheit, Reproduzierbarkeit, Kosten und Betrieb, bei WuffChat die Antwortqualität
  und die Robustheit gegen Manipulationsversuche, bei klarflux, dass nichts Relevantes
  verloren geht und nichts Irrelevantes bleibt.
- **Lieferkette:** Trivy prüft in jeder CI die Abhängigkeiten auf bekannte
  Schwachstellen, fremde Actions sind auf den Commit-Hash festgelegt, also auf genau
  eine unveränderliche Version, und Dependabot hält sie aktuell.
- **Erosion:** Die CI meldet Dateien über 300 Zeilen, Ausnahmen stehen mit Begründung
  in einer Liste.
- **Kleine Sessions:** eine Session pro Phase und Issue, eine Übergabe im Issue, und eine
  kurze CLAUDE.md, die auf weitere Dokumente verweist, statt alles selbst zu enthalten.
- **Evaluationen:** Bei Änderungen an Prompts läuft nur ein kleines Smoke-Set, der
  vollständige Testsatz erst vor der Abnahme.

Die Lieferkette kam sofort als eigene Story in jedes Projekt, weil sie ein
Sicherheitsrisiko war. Alles andere wird mitgenommen, sobald eine Story die
betroffenen Dateien ohnehin anfasst.

## Ergebnis

WuffChat hat die Basis am selben Tag übernommen, klarflux am nächsten, und halokline
hat sie von Anfang an, mit eigenen Qualitätszielen für ein
Forschungsprojekt. Für mich heißt das vor allem, dass ich Ergebnisse an
aufgeschriebenen Zielen messen kann statt an meinem Eindruck, und dass die Agenten ihr
Feedback von Prüfungen bekommen und nicht von meinem Code-Review, das es ja bewusst
nicht gibt. Der Preis steht auch in der ADR: mehrere Qualitätsdokumente, die gepflegt
werden müssen, Pipelines, die durch die Hashes schwerer zu lesen sind, und mehr
Update-Pull-Requests, die wir deshalb wöchentlich bündeln.
