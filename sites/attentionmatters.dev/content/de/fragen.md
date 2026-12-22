---
title: "Fragen aus der Praxis"
description: "Vom Problem zur Anwendung mit KI: Ziel klären, Machbarkeit prüfen, Qualität und Sicherheit nachweisen, betreiben und einführen. Mit Beispielen aus Beruf und eigenen Anwendungen."
layout: "questions"
area: "home"
slug: "fragen"
---

## Welches Problem lohnt sich zu lösen? {#nutzen}

Am Anfang steht ein gemeinsames Ziel. Alle, die für den Erfolg gebraucht werden, müssen dasselbe Verständnis davon haben, was erreicht werden soll, sonst funktioniert auch die beste Lösung nicht. Danach klären wir gemeinsam, was diesem Ziel im Weg steht. Ich arbeite agil und zielorientiert: in kleinen Schritten und immer am nächstliegenden Engpass.

**Ein Beispiel:** Ein Unternehmen wollte seine in die Jahre gekommene Finanzsoftware durch eine zeitgemäße Cloud-Lösung ersetzen. Dringender war aber zunächst etwas anderes: Das alte System war so langsam, dass die Arbeit darunter litt. Also habe ich zuerst die Performance-Probleme gelöst, damit man wieder arbeiten konnte. Danach habe ich die neue Lösung ausgewählt und die Ablösung begleitet.

Bei klarflux war der Engpass die Zeit, aus sehr vielen Anzeigen die passenden herauszulesen. Deshalb erledigt Code alles, was festen Regeln folgt, und ein Sprachmodell beurteilt die Inhalte. Die Entscheidung bleibt bei mir.

**Woran man das sieht:**

- [klarflux: Problem, Lösungsansatz, Outcome]({{< relref "/klarflux" >}})
- [Meine Berufserfahrung]({{< relref "/ueber-mich#erfahrung" >}})

## Hilft KI hier wirklich, und welche Lösung passt? {#machbarkeit}

Wo feste Regeln ausreichen, braucht es kein Sprachmodell. Wo Inhalte zu beurteilen sind, klärt ein kurzer Versuch besser als eine lange Diskussion, ob ein Modell die Aufgabe zuverlässig genug löst. Dafür braucht er eine genaue Frage, mindestens zwei Wege zum Vergleich und einen festen Zeitrahmen.

**Ein Beispiel:** Bei WuffChat war offen, wie das Modell an sein Wissen kommt: Es kann bei jeder Antwort alles mitlesen oder einzeln nachschlagen. In zwei Läufen mit je 15 Szenarien unterschieden sich die Ergebnisse nicht stärker, als sie ohnehin von Lauf zu Lauf schwanken. Das Mitlesen antwortete aber im Median in knapp zwei statt etwa 3,7 Sekunden und kommt mit weniger Code aus. Also wurde es der einfachere Weg.

Das gilt für eine kleine Wissensbasis und hängt davon ab, dass der Modellanbieter wiederkehrende Eingaben zwischenspeichert. Wächst das Wissen deutlich, stellen wir die Frage neu, und die Schwelle dafür steht schon fest.

**Woran man das sieht:**

- [Muss eine KI ihr Wissen nachschlagen?]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [Alle Messwerte zum Vergleich (ADR-009)](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)
- [Warum die KI bei klarflux nur urteilt (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)

## Wann ist eine KI verlässlich und sicher? {#verlass}

Wenn vorher feststeht, was eine gute Antwort ist, und danach regelmäßig gemessen wird. Sonst prüft man nur das eigene Bauchgefühl.

**Ein Beispiel:** Für WuffChat haben wir zuerst die Testfälle geschrieben und dann die Anweisungen an das Modell. Ändern sich Anweisungen, Wissen oder Modell, messen wir wieder an denselben Fällen: Mindestens 85 Prozent der Kriterien müssen erfüllt sein und alle kritischen Fälle bestehen. Am 9. Dezember gelang das zum ersten Mal, mit 87,7 Prozent über zwei vollständige Läufe.

Solche Zahlen gelten für die festgelegten Kriterien und nicht für jede denkbare Frage. Stichproben durch einen Menschen bleiben deshalb nötig.

### Sicherheit und Datenschutz {#schutz}

Beides gehört in den Entwurf und nicht in die letzte Prüfung vor dem Start. Wer Software in ein reguliertes Unternehmen bringt, muss außerdem verstehen, wie solche Unternehmen ticken. Das habe ich im Detail gelernt: Ich habe die Steuerung der IT nach MaRisk, BAIT und DORA aufgebaut, und zwar in der Organisation, in den Abläufen und in den Dokumenten. Ich habe Auslagerungsverträge gestaltet und verhandelt, KPIs und SLAs festgelegt und nachgehalten, ob sie eingehalten werden. Beim Einsatz von KI gehören auch der AI Act und die DSGVO dazu.

Auch meine eigenen Anwendungen folgen diesem Gedanken. Eine Stellenanzeige kann versteckte Anweisungen an die KI enthalten. klarflux behandelt solche Texte wie Post von Fremden: Das Modell soll sie lesen, aber nicht befolgen. Der erste Angriffstest zeigte, dass unser Schutz dafür nicht reichte. Nach der Korrektur hat das Modell die eingeschleuste Antwort in 14 Läufen kein einziges Mal gegeben. Persönliche Bewerbungsdaten kommen nicht ins Repository, und die Testdaten sind erfunden.

**Woran man das sieht:**

- [Erst der Maßstab, dann der Prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [Aktuelle Zahlen zu WuffChat]({{< relref "/wuffchat#performance" >}})
- [Wenn ein fremder Text der KI Befehle gibt]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Datenschutz ab dem ersten Commit (ADR-0011)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)

## Wie wird aus einem Prototyp ein stabiler Betrieb? {#betrieb}

Mit klaren Kriterien, wenig Handarbeit und einem Plan für den Ausfall. Ein Prototyp zeigt, dass etwas geht. Der Betrieb zeigt, ob es auch morgen noch geht.

**Ein Beispiel:** Im Dezember waren meine Seiten rund eine halbe Stunde nicht erreichbar, weil ich einen Wert von Hand falsch kopiert hatte. Wir haben die Ursache aufgeschrieben und den Handgriff abgeschafft. Den Neuaufbau stoße ich heute nur noch an, und die Pipeline meldet erst dann Erfolg, wenn alle vorgesehenen Bausteine bereit sind. Ob die Anwendungen danach erreichbar bleiben, messen wir getrennt davon von außen.

fruehlux läuft auf einem einzelnen Server, und dafür sind 99 Prozent Erreichbarkeit im Monat das Ziel. In einem Unternehmen richtet sich das Ziel danach, welche Folgen ein Ausfall hat.

### Kontrolle, wenn KI die Software entwickelt {#kontrolle}

Kontrolle entsteht, indem man den Rahmen gestaltet, statt jede Zeile zu lesen. Ich lege fest, was gebaut wird, woran ich das Ergebnis erkenne und welche Entscheidungen ich nicht delegiere. Claude schreibt den Code, und jede Änderung durchläuft automatische Prüfungen. Erhöht eine Änderung Risiken oder Kosten spürbar, wartet sie auf meine Entscheidung.

**Woran man das sieht:**

- [Ein Schlüssel, den niemand mehr kopiert]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Aktuelle Zahlen zu fruehlux]({{< relref "/fruehlux#performance" >}})
- [Kontrolle, ohne jede Zeile zu lesen]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Wer entscheidet was (ADR-0013)](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## Wie kommt eine Lösung im Unternehmen an? {#einfuehrung}

Eine Lösung wirkt erst, wenn Menschen mit ihr arbeiten, und zwar auch dann noch, wenn das Projektteam nicht mehr dabei ist. Dafür müssen Fachbereich, IT und Geschäftsführung früh an einem Tisch sitzen und jeder Schritt verständlich sein.

**Ein Beispiel:** Bei der Einführung einer Cloud-Software in einem international tätigen Unternehmen habe ich mit dem Kunden die Ziele vereinbart. Die großen Büros habe ich in Workshops vor Ort begleitet, bis sie selbstständig weiterarbeiten konnten. Aus diesem Vorgehen entstand ein Leitfaden, mit dem der Kunde die Software in seinen kleineren Regionalbüros selbst eingeführt hat. So hing die Einführung nicht mehr von meinem Team ab.

**Woran man das sieht:**

- [Meine Berufserfahrung]({{< relref "/ueber-mich#erfahrung" >}})
