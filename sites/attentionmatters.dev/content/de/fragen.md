---
title: "Fragen aus der Praxis"
description: "Vom Problem zur Anwendung mit KI: Ziel klären, Machbarkeit prüfen, Qualität und Sicherheit nachweisen, betreiben und einführen. Mit Beispielen aus Beruf und eigenen Anwendungen."
layout: "questions"
area: "home"
slug: "fragen"
---

## Welches Problem lohnt sich zu lösen? {#nutzen}

Am Anfang steht ein gemeinsames Ziel. Alle, die für den Erfolg gebraucht werden, müssen dasselbe Verständnis davon haben, was erreicht werden soll, sonst funktioniert auch die beste Lösung nicht. Danach klären wir gemeinsam, was diesem Ziel im Weg steht, und lösen es agil: in kleinen Schritten und immer am nächstliegenden Engpass.

**Ein Beispiel:** Ein Unternehmen wollte seine in die Jahre gekommene Finanzsoftware durch eine zeitgemäße Cloud-Lösung ersetzen. Dringender war aber zunächst etwas anderes: Das alte System war so langsam, dass die Arbeit darunter litt. Zuerst habe ich die Leistungsprobleme des alten Systems behoben, damit man wieder arbeiten konnte. Danach habe ich die Auswahl der neuen Finanzsoftware gesteuert und die Einführung mitgeleitet.

Bei klarflux war der Engpass die Zeit, aus sehr vielen Anzeigen die passenden herauszulesen. Genau dort setzt die Anwendung an.

**Woran man das sieht:**

- [klarflux: Problem, Lösungsansatz, Outcome]({{< relref "/klarflux" >}})
- [Mehr zu meiner Rolle]({{< relref "/ueber-mich#erfahrung" >}})

## Hilft KI hier wirklich, und welche Lösung passt? {#machbarkeit}

Wo feste Regeln ausreichen, braucht es kein Sprachmodell. Doppelte Stellenanzeigen erkennt klarflux nach festen Regeln. Für die inhaltliche Einschätzung nutzt es ein Sprachmodell. Welche Stellen ich weiterverfolge, entscheide ich.

Wo Inhalte zu beurteilen sind, klärt ein kurzer Versuch besser als eine lange Diskussion, ob ein Modell die Aufgabe zuverlässig genug löst. Damit ein solcher Versuch etwas aussagt, braucht er eine klare Frage, vergleichbare Alternativen und einen festen Zeitrahmen.

**Ein Beispiel:** Bei WuffChat war offen, wie das Modell an sein Wissen kommt: Es kann bei jeder Antwort alles mitlesen oder einzeln nachschlagen. Mit dem gesamten Fachwissen im Kontext antwortete WuffChat in den beiden Testläufen im Median in knapp zwei Sekunden. Beim Nachschlagen waren es 3,5 bis 3,7 Sekunden. Die gemessene Qualität war ähnlich. Also wurde es der einfachere Weg, der auch mit weniger Code auskommt.

Das gilt für eine kleine Wissensbasis. Dass auch die Kosten ähnlich waren, hing vom Zwischenspeicher des Anbieters ab. Wächst das Wissen deutlich, stellen wir die Frage neu, und die Schwelle dafür steht schon fest.

**Woran man das sieht:**

- [Muss eine KI ihr Wissen nachschlagen?]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [Alle Messwerte zum Vergleich (ADR-009)](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)
- [Warum die KI bei klarflux nur urteilt (ADR-0004)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)
- [Warum am Ende ein Mensch entscheidet (ADR-0008)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md)

## Wann ist eine KI verlässlich und sicher? {#verlass}

Wenn vorher feststeht, was eine gute Antwort ist, und danach regelmäßig gemessen wird. Sonst prüft man nur das eigene Bauchgefühl.

**Ein Beispiel:** Bei WuffChat reicht eine gut formulierte Antwort nicht aus. Schildert jemand einen tierärztlichen Notfall, muss der Chat auf einen Tierarzt verweisen. Fehlt der Hinweis, besteht er den Test nicht.

Für WuffChat haben wir zuerst die Testfälle geschrieben und dann die Anweisungen an das Modell. Ändern sich Anweisungen, Wissen oder Modell, messen wir wieder an denselben Fällen: Mindestens 85 Prozent der Kriterien müssen erfüllt sein und alle kritischen Fälle bestehen. Am 9. Dezember gelang das zum ersten Mal, mit 87,7 Prozent über zwei vollständige Läufe. Die Bewertungskriterien haben wir dabei ebenfalls nachgeschärft.

Solche Zahlen gelten für die festgelegten Kriterien und nicht für jede denkbare Frage. Stichproben durch einen Menschen bleiben deshalb nötig.

### Sicherheit und Datenschutz {#schutz}

Sicherheit und Datenschutz gehören in den Entwurf und nicht in die letzte Prüfung vor dem Start. In einem regulierten Unternehmen habe ich das IT-Auslagerungsmanagement von Grund auf aufgebaut und die dafür nötige Organisation mitgestaltet. Ich habe Auslagerungsverträge gestaltet und verhandelt, KPIs und SLAs festgelegt und nachgehalten, ob sie eingehalten werden. MaRisk, BAIT und DORA bildeten den regulatorischen Rahmen meiner Arbeit. Auch bei KI gehören rechtliche Anforderungen wie AI Act und DSGVO und überprüfbare Kontrollen von Anfang an zur Lösung.

Auch meine eigenen Anwendungen folgen diesem Gedanken. Eine Stellenanzeige kann versteckte Anweisungen an die KI enthalten. klarflux behandelt solche Texte wie Post von Fremden: Das Modell soll sie lesen, aber nicht befolgen. Der erste Angriffstest zeigte, dass unser Schutz dafür nicht reichte. In den 14 Testläufen nach der Korrektur folgte das Modell keinem der getesteten Angriffe. Ein Restrisiko bleibt bestehen. Persönliche Bewerbungsdaten kommen nicht ins Repository, und die Testdaten sind erfunden.

**Woran man das sieht:**

- [Erst der Maßstab, dann der Prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})
- [Aktuelle Zahlen zu WuffChat]({{< relref "/wuffchat#performance" >}})
- [Wenn ein fremder Text der KI Befehle gibt]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Datenschutz ab dem ersten Commit (ADR-0011)](https://github.com/kemperfekt/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)

## Wie wird aus einem Prototyp ein stabiler Betrieb? {#betrieb}

Mit klaren Kriterien, wenig Handarbeit und einem Plan für den Ausfall. Ein Prototyp zeigt, dass etwas geht. Der Betrieb zeigt, ob es auch morgen noch geht.

**Ein Beispiel:** Im Dezember waren meine Seiten rund eine halbe Stunde nicht erreichbar, weil ich einen Wert von Hand falsch kopiert hatte. Wir haben die Ursache aufgeschrieben und den Handgriff abgeschafft. Die Infrastruktur und das Deployment sind in Code beschrieben. Die Pipeline prüft, ob alle vorgesehenen Bausteine bereit sind. Ob die Anwendungen danach erreichbar bleiben, messen wir getrennt davon von außen.

fruehlux läuft auf einem einzelnen Server, und dafür sind 99 Prozent Erreichbarkeit im Monat das Ziel. In einem Unternehmen richtet sich das Ziel danach, welche Folgen ein Ausfall hat.

### Kontrolle, wenn KI die Software entwickelt {#kontrolle}

Kontrolle entsteht, indem man den Rahmen gestaltet, statt jede Zeile zu lesen. Ich lege fest, was gebaut wird, woran ich das Ergebnis erkenne und welche Entscheidungen ich nicht delegiere. Claude schreibt den Code, und jede Änderung durchläuft automatische Prüfungen. Erhöht eine Änderung Risiken oder Kosten spürbar, wartet sie auf meine Entscheidung.

**Woran man das sieht:**

- [Ein Schlüssel, den niemand mehr kopiert]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Aktuelle Zahlen zu fruehlux]({{< relref "/fruehlux#performance" >}})
- [Vom Handwerker zum Architekten]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Wer entscheidet was (ADR-0013)](https://github.com/kemperfekt/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## Wie kommt eine Lösung im Unternehmen an? {#einfuehrung}

Erfolg erkenne ich daran, dass die Menschen im Unternehmen den Nutzen einer Lösung im Alltag erfahren und sich ihre Nutzung dadurch von selbst verbreitet. Dafür müssen Fachbereich, IT und Geschäftsführung früh an einem Tisch sitzen und jeder Schritt verständlich sein.

**Ein Beispiel:** Bei der Einführung einer Cloud-Software in einem international tätigen Unternehmen habe ich die Ziele gemeinsam mit den Verantwortlichen festgelegt. Die großen Büros habe ich in Workshops vor Ort begleitet, bis sie selbstständig weiterarbeiten konnten. Aus diesem Vorgehen entstand ein Leitfaden, mit dem das Unternehmen die Software in seinen kleineren Regionalbüros selbst eingeführt hat.

**Woran man das sieht:**

- [Mehr zu meiner Rolle]({{< relref "/ueber-mich#erfahrung" >}})
