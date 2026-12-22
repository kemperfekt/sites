---
title: "Sechs Fragen aus der Praxis"
description: "Vom Problem zur Lösung mit KI: Nutzen klären, Machbarkeit prüfen, Qualität messen, absichern, betreiben und einführen. Mit Beispielen aus eigenen Projekten."
layout: "questions"
area: "home"
slug: "fragen"
---

## Welches Problem lohnt sich zu lösen? {#nutzen}

Am Anfang steht ein Engpass und keine Technologie. Ich kläre zuerst, wo Zeit oder Qualität verloren geht, welche Rahmenbedingungen gelten und woran man den Erfolg erkennt. Daraus entsteht eine Beschreibung, mit der Fachbereich und Entwicklung dasselbe meinen.

**Ein Beispiel:** Bei klarflux war der Engpass der Aufwand, aus sehr vielen Anzeigen die wenigen passenden herauszulesen. Deshalb erledigt Code alles, was festen Regeln folgt, die KI beurteilt nur den Inhalt, und die Entscheidung bleibt beim Menschen.

klarflux hat bisher einen einzigen Nutzer, nämlich mich. In einem Unternehmen entscheiden mehr Menschen mit, und diese Seite kenne ich aus [meiner Berufserfahrung]({{< relref "/ueber-mich#erfahrung" >}}).

- [klarflux: Problem, Lösungsansatz, Outcome]({{< relref "/klarflux" >}})
- [Warum die KI nur urteilt (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)

## Hilft KI hier wirklich, und welche Lösung passt? {#machbarkeit}

Das klärt ein kurzer Versuch besser als eine lange Diskussion. Dafür braucht er eine genaue Frage, mindestens zwei Wege zum Vergleich und einen festen Zeitrahmen.

**Ein Beispiel:** WuffChat kann sein Wissen bei jeder Antwort vollständig mitlesen oder einzeln nachschlagen. Beide Wege waren im Versuch gleich gut, aber das Mitlesen antwortete in knapp zwei statt etwa 3,7 Sekunden und kommt mit weniger Code aus. Also wurde es der einfachere Weg.

Das Ergebnis gilt für eine kleine Wissensbasis und 15 Testszenarien. Wächst das Wissen deutlich, stellen wir die Frage neu, und die Schwelle dafür steht schon fest.

- [Das ganze Wissen auf einmal]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [Die Architektur stand, nur die Quote fehlte]({{< relref "/journal/2026-11-27-klarflux-quote-429" >}})

## Wann kann man sich auf eine KI verlassen? {#verlass}

Wenn vorher feststeht, was eine gute Antwort ist, und danach regelmäßig gemessen wird. Sonst prüft man nur das eigene Bauchgefühl.

**Ein Beispiel:** Für WuffChat haben wir zuerst die Testfälle geschrieben und dann die Anweisungen an das Modell. Freigegeben wird eine Änderung nur, wenn mindestens 85 Prozent der Kriterien erfüllt sind und alle kritischen Fälle bestehen. Bei klarflux lief eine neue Prüfung erst nur zur Probe mit und wurde an meinen eigenen Entscheidungen gemessen, bevor sie etwas aussortieren durfte.

Solche Zahlen gelten für die festgelegten Kriterien und nicht für jede denkbare Frage. Stichproben durch einen Menschen bleiben deshalb nötig.

- [Erst der Maßstab, dann der Prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [Erst mit Fahrlehrer, dann allein]({{< relref "/journal/2026-12-09-klarflux-no-gos" >}})
- [Aktuelle Zahlen zu WuffChat]({{< relref "/wuffchat#performance" >}})

## Wie bleiben Sicherheit und Datenschutz von Anfang an dabei? {#schutz}

Indem sie Teil des Entwurfs sind und nicht die letzte Prüfung vor dem Start. Ich frage früh, welche Daten eine Lösung wirklich braucht, was schiefgehen kann und welche Entscheidung ein Mensch treffen muss.

**Ein Beispiel:** Eine Stellenanzeige kann versteckte Anweisungen an die KI enthalten. klarflux behandelt solche Texte wie Post von Fremden: Sie werden gelesen, aber nicht befolgt. Im ersten Test ließ sich der Schutz noch umgehen. Diese Lücke haben wir geschlossen und prüfen sie seitdem mit eigenen Angriffstests.

Das Risiko ist kleiner, aber nicht weg. Meine Projekte orientieren sich an anerkannten Standards, sie sind nicht zertifiziert.

- [Stellenanzeigen sind fremde Daten]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Offen für alle, mit Zaun]({{< relref "/journal/2026-12-11-wuffchat-probegespraeche" >}})

## Wie wird aus einem Prototyp ein verlässlicher Betrieb? {#betrieb}

Mit klaren Kriterien, wenig Handarbeit und einem Plan für den Ausfall. Ein Prototyp zeigt, dass etwas geht. Der Betrieb zeigt, ob es auch morgen noch geht.

**Ein Beispiel:** Im Dezember waren meine Seiten rund eine halbe Stunde nicht erreichbar, weil ich einen Wert von Hand falsch kopiert hatte. Wir haben die Ursache aufgeschrieben und den Handgriff abgeschafft. Seitdem baut sich die Plattform aus Code neu auf und meldet erst dann Erfolg, wenn wirklich alles läuft.

fruehlux ist mein eigenes Labor auf einem einzelnen Server. Das Ziel von 99 Prozent Erreichbarkeit passt dazu, für ein kritisches System wäre es zu wenig.

- [Ein Schlüssel, den niemand mehr kopiert]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Wann ist eine Plattform stabil?]({{< relref "/journal/2026-12-12-wann-ist-eine-plattform-stabil" >}})
- [Aktuelle Zahlen zu fruehlux]({{< relref "/fruehlux#performance" >}})

## Wie kommt eine Lösung im Unternehmen an? {#einfuehrung}

Eine Lösung wirkt erst, wenn Menschen mit ihr arbeiten. Dafür müssen Fachbereich, IT und Geschäftsführung früh an einem Tisch sitzen und jeder Schritt verständlich sein, auch für die, die ihn nicht selbst bauen.

**Ein Beispiel:** Hier zählt vor allem meine Berufserfahrung. Ich habe Anforderungen mit Fachbereichen und Geschäftsführung priorisiert, die Auswahl einer Finanzsoftware gesteuert und ihre Einführung mitgeleitet. Davor habe ich eine Cloud-Software bei internationalen Unternehmenskunden eingeführt.

Meine Laborprojekte zeigen, wie ich baue und entscheide. Eine Einführung bei Kunden belegen sie nicht.

- [Meine Berufserfahrung]({{< relref "/ueber-mich#erfahrung" >}})
- [Vom Handwerker zum Architekten]({{< relref "/journal/2026-12-04-architektenrolle" >}})
