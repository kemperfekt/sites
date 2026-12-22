---
title: "Fragen aus der Praxis"
description: "Vom Problem zur Lösung mit KI: Nutzen klären, Machbarkeit prüfen, Qualität messen, absichern, betreiben, KI-Agenten steuern und einführen. Mit Beispielen aus Beruf und eigenen Projekten."
layout: "questions"
area: "home"
slug: "fragen"
---

## Welches Problem lohnt sich zu lösen? {#nutzen}

Bevor ich eine Lösung entwerfe, kläre ich, welchen Aufwand sie vermeiden oder welche Entscheidung sie verbessern soll. Dazu gehören die Rahmenbedingungen und die Frage, woran man den Erfolg erkennt. Daraus entsteht eine Beschreibung, mit der Fachbereich und Entwicklung dasselbe meinen.

**Ein Beispiel:** Für die Ablösung einer Finanzsoftware habe ich einen Business Case erarbeitet, den die Geschäftsführung genehmigt hat. Bei klarflux ist das Problem kleiner: sehr viele Anzeigen und wenig Zeit, die passenden herauszulesen. Deshalb erledigt Code alles, was festen Regeln folgt, und ein Sprachmodell beurteilt die Inhalte. Welche Regeln gelten und ob ich mich bewerbe, entscheide ich.

Ein genehmigter Business Case ist eine begründete Erwartung und noch kein Nachweis, dass der Nutzen eintritt. klarflux hat bisher einen einzigen Nutzer, nämlich mich.

- [klarflux: Problem, Lösungsansatz, Outcome]({{< relref "/klarflux" >}})
- [Warum Regeln erst nach meiner Zustimmung gelten (ADR-0008)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md)

## Hilft KI hier wirklich, und welche Lösung passt? {#machbarkeit}

Wo feste Regeln ausreichen, braucht es kein Sprachmodell. Wo Inhalte zu beurteilen sind, klärt ein kurzer Versuch besser als eine lange Diskussion, ob ein Modell die Aufgabe zuverlässig genug löst. Dafür braucht er eine genaue Frage, mindestens zwei Wege zum Vergleich und einen festen Zeitrahmen.

**Ein Beispiel:** klarflux ruft Anzeigen mit normalem Code ab und fragt das Modell nur, wo es etwas zu beurteilen gibt. Bei WuffChat war offen, wie das Modell an sein Wissen kommt: Es kann bei jeder Antwort alles mitlesen oder einzeln nachschlagen. In zwei Läufen mit je 15 Szenarien unterschieden sich die Ergebnisse nicht stärker, als sie ohnehin von Lauf zu Lauf schwanken. Das Mitlesen antwortete aber im Median in knapp zwei statt etwa 3,7 Sekunden und kommt mit weniger Code aus. Also wurde es der einfachere Weg.

Das gilt für eine kleine Wissensbasis und hängt davon ab, dass der Modellanbieter wiederkehrende Eingaben zwischenspeichert. Wächst das Wissen deutlich, stellen wir die Frage neu, und die Schwelle dafür steht schon fest.

- [Warum die KI nur urteilt (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)
- [Das ganze Wissen auf einmal]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [Alle Messwerte zum Vergleich (ADR-009)](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)

## Wann kann man sich auf eine KI verlassen? {#verlass}

Wenn vorher feststeht, was eine gute Antwort ist, und danach regelmäßig gemessen wird. Sonst prüft man nur das eigene Bauchgefühl.

**Ein Beispiel:** Für WuffChat haben wir zuerst die Testfälle geschrieben und dann die Anweisungen an das Modell. Ändern sich Anweisungen, Wissen oder Modell, messen wir wieder an denselben Fällen: Mindestens 85 Prozent der Kriterien müssen erfüllt sein und alle kritischen Fälle bestehen. Am 9. Dezember gelang das zum ersten Mal, mit 87,7 Prozent über zwei vollständige Läufe. Bei klarflux lief eine neue Prüfung erst nur zur Probe mit und wurde an meinen eigenen Entscheidungen gemessen, bevor sie etwas aussortieren durfte.

Solche Zahlen gelten für die festgelegten Kriterien und nicht für jede denkbare Frage. Stichproben durch einen Menschen bleiben deshalb nötig.

- [Erst der Maßstab, dann der Prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [Erst mit Fahrlehrer, dann allein]({{< relref "/journal/2026-12-09-klarflux-no-gos" >}})
- [Aktuelle Zahlen zu WuffChat]({{< relref "/wuffchat#performance" >}})

## Wie bleiben Sicherheit und Datenschutz von Anfang an dabei? {#schutz}

Indem sie Teil des Entwurfs sind und nicht die letzte Prüfung vor dem Start. Ich frage früh, welche Daten eine Lösung wirklich braucht, was schiefgehen kann und welche Entscheidung ein Mensch treffen muss.

**Ein Beispiel:** Eine Stellenanzeige kann versteckte Anweisungen an die KI enthalten. klarflux behandelt solche Texte wie Post von Fremden: Das Modell soll sie lesen, aber nicht befolgen. Der erste Angriffstest zeigte, dass unser Schutz dafür nicht reichte. Nach der Korrektur hat das Modell die eingeschleuste Antwort in 14 Läufen kein einziges Mal gegeben. Auch der Datenschutz gehört zum Entwurf: Persönliche Bewerbungsdaten kommen nicht ins Repository, und die Testdaten sind erfunden.

Das Risiko ist kleiner, aber nicht weg. Meine Projekte orientieren sich an anerkannten Standards, sie sind nicht zertifiziert. In einem Unternehmen müssen Datenflüsse, Zugriffsrechte und regulatorische Anforderungen neu bewertet werden.

- [Stellenanzeigen sind fremde Daten]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Datenschutz ab dem ersten Commit (ADR-0011)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)
- [Qualitätsziele nach ISO/IEC 25010 am Beispiel fruehlux](https://github.com/kemperfekt/fruehlux/blob/main/docs/quality.md)

## Wie wird aus einem Prototyp ein verlässlicher Betrieb? {#betrieb}

Mit klaren Kriterien, wenig Handarbeit und einem Plan für den Ausfall. Ein Prototyp zeigt, dass etwas geht. Der Betrieb zeigt, ob es auch morgen noch geht.

**Ein Beispiel:** Im Dezember waren meine Seiten rund eine halbe Stunde nicht erreichbar, weil ich einen Wert von Hand falsch kopiert hatte. Wir haben die Ursache aufgeschrieben und den Handgriff abgeschafft. Den Neuaufbau stoße ich heute nur noch an, und die Pipeline meldet erst dann Erfolg, wenn alle vorgesehenen Bausteine bereit sind. Ob die Anwendungen danach erreichbar bleiben, messen wir getrennt davon von außen.

fruehlux ist mein eigenes Labor auf einem einzelnen Server, und dafür sind 99 Prozent Erreichbarkeit im Monat das Ziel. In einem Unternehmen richtet sich das Ziel danach, welche Folgen ein Ausfall hat.

- [Ein Schlüssel, den niemand mehr kopiert]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Wann ist eine Plattform stabil?]({{< relref "/journal/2026-12-12-wann-ist-eine-plattform-stabil" >}})
- [Aktuelle Zahlen zu fruehlux]({{< relref "/fruehlux#performance" >}})

## Wie behält man die Kontrolle, wenn KI die Software entwickelt? {#kontrolle}

Indem man den Rahmen gestaltet, statt jede Zeile zu lesen. Ich lege fest, was gebaut wird, woran ich das Ergebnis erkenne und welche Entscheidungen ich nicht delegiere.

**Ein Beispiel:** Bei fruehlux habe ich anfangs jeden Schritt selbst freigegeben. Damit war ich der Engpass und konnte viele Details trotzdem nicht beurteilen. Heute schreibt Claude den Code, und jede Änderung durchläuft automatische Prüfungen. Erhöht eine Änderung Risiken oder Kosten spürbar, muss sie gemeldet werden und wartet auf meine Entscheidung.

Automatische Prüfungen finden nur, wonach sie suchen. Erprobt ist diese Arbeitsweise in meinem Labor, mit einem Menschen und mehreren KI-Agenten. In einem Team kommt die Frage dazu, wer wofür verantwortlich ist.

- [Vom Handwerker zum Architekten]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Wer entscheidet was (ADR-0013)](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## Wie kommt eine Lösung im Unternehmen an? {#einfuehrung}

Eine Lösung wirkt erst, wenn Menschen mit ihr arbeiten, und zwar auch dann noch, wenn das Projektteam nicht mehr dabei ist. Dafür müssen Fachbereich, IT und Geschäftsführung früh an einem Tisch sitzen und jeder Schritt verständlich sein.

**Ein Beispiel:** Bei der Einführung einer Cloud-Software in einem international tätigen Unternehmen habe ich mit dem Kunden die Ziele vereinbart. Die großen Büros habe ich in Workshops vor Ort begleitet, bis sie selbstständig weiterarbeiten konnten. Aus diesem Vorgehen entstand ein Leitfaden, mit dem der Kunde die Software in seinen kleineren Regionalbüros selbst eingeführt hat. So hing die Einführung nicht mehr von meinem Team ab.

Dieses Beispiel stammt aus meinem Berufsleben. Meine Laborprojekte zeigen, wie ich baue und entscheide, eine Einführung bei Kunden belegen sie nicht.

- [Meine Berufserfahrung]({{< relref "/ueber-mich#erfahrung" >}})
