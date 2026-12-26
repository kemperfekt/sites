---
title: "Fragen aus der Praxis"
seoTitle: "Wann passt KI? Fragen aus der Praxis"
description: "Vom Kundenproblem zur betriebenen Software: wann KI passt, wie man Qualität misst, Sicherheit und Verantwortung regelt und Software im Unternehmen einführt."
layout: "questions"
area: "home"
slug: "fragen"
---

## Wie wird aus einem Kundenproblem eine passende Softwarelösung? {#nutzen}

Kunden beschreiben ihre Anforderungen häufig bereits in Form einer Lösung. Mich interessiert, welches Problem dahinterliegt. Gerade bei komplexen Softwareprodukten ergeben sich aus einem gemeinsamen Verständnis des Problems oft Möglichkeiten, die weder der Kunde noch der Softwareanbieter zuvor gesehen haben.

An dieser Schnittstelle liegt meine berufliche Stärke: die Bedürfnisse der Menschen und die Möglichkeiten der Technologie zu verstehen und daraus gemeinsam einen Weg zum Ziel zu entwickeln.

**Woran man das sieht:**

- [Mehr zu meiner Rolle]({{< relref "/ueber-mich#erfahrung" >}})

## Wann ist KI die richtige Technologie? {#machbarkeit}

Eine interessante Architekturfrage ist, welche Aufgaben ein Sprachmodell übernehmen sollte und welche sich mit klassischen Verfahren besser lösen lassen. Bei klarflux, meiner Anwendung zur Automatisierung der Stellensuche, folgt die Verarbeitung der Daten festen Regeln, während ein Sprachmodell die Inhalte bewertet.

Auch innerhalb einer KI-Anwendung lohnt sich die Abwägung. Für meinen Chatbot WuffChat habe ich den gezielten Abruf von Fachwissen, ähnlich einem RAG-Verfahren, mit der Bereitstellung des gesamten Wissens im Kontext verglichen. Die einfachere Architektur lieferte in den Tests vergleichbare Qualität bei deutlich kürzerer Antwortzeit.

**Woran man das sieht:**

- [Muss eine KI ihr Wissen nachschlagen?]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}})
- [Alle Messwerte zum Vergleich (ADR-009)](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md)
- [Warum die KI bei klarflux nur urteilt (ADR-0004)](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md)

### Wie lässt sich die Qualität einer KI-Anwendung messen? {#verlass}

Eine KI kann sehr gute Ergebnisse liefern und trotzdem wesentliche Informationen übersehen.

Bei meiner Workflow-Automatisierung klarflux bewerte ich sowohl den Anteil relevanter Treffer (Precision) als auch die Vollständigkeit der Auswahl (Recall). Während sich gute und schlechte Treffer direkt beurteilen lassen, braucht es für die übersehenen Treffer eine unabhängige Stichprobe.

Diese Bewertungen ermöglichen es, gezielt die Stellen im KI-Prozess zu verbessern, an denen sich der Nutzen der KI entscheidet.

**Woran man das sieht:**

- [Messen, was klarflux nicht zeigt]({{< relref "/journal/2026-12-16-klarflux-evaluation" >}})
- [Precision und Recall im Glossar]({{< relref "/glossar/precision-und-recall" >}})
- [Erst der Maßstab, dann der Prompt]({{< relref "/journal/2026-12-09-wuffchat-testset-und-prompt" >}})

## Wie lassen sich Sicherheit und Verantwortung gewährleisten? {#schutz}

Aus meiner Arbeit im regulierten Finanzumfeld habe ich verinnerlicht, wie eng Architektur, organisatorische Verantwortung und regulatorische Anforderungen miteinander verbunden sind.

Der Einsatz von KI bringt weitere Herausforderungen mit sich. Ein KI-Agent kann eine falsche Schlussfolgerung ziehen und daraufhin einen Geschäftsprozess auslösen, obwohl sämtliche technischen Komponenten fehlerfrei funktionieren.

Bei klarflux trenne ich deshalb zwischen Bewertung, Entscheidung und Handlung. Die KI darf beispielsweise neue Regeln vorschlagen, nach denen sie Stellenanzeigen bewertet. In Kraft treten diese erst nach meiner Freigabe. Handlungen mit Außenwirkung bleiben dem Menschen vorbehalten.

**Woran man das sieht:**

- [Warum am Ende ein Mensch entscheidet (ADR-0008)](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md)
- [Wenn ein fremder Text der KI Befehle gibt]({{< relref "/journal/2026-12-09-klarflux-fremde-daten" >}})
- [Datenschutz ab dem ersten Commit (ADR-0011)](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0011-privacy-by-design.md)

## Wie wird aus einem Prototyp eine zuverlässig betriebene Anwendung? {#betrieb}

Ein funktionierender Prototyp sagt noch wenig darüber aus, wie zuverlässig sich eine Anwendung betreiben und weiterentwickeln lässt.

Mit fruehlux habe ich eine Cloud-Plattform auf Basis von Kubernetes, Infrastructure as Code und GitOps aufgebaut. Automatisierte Deployments machen den Betrieb reproduzierbar, unabhängiges Monitoring macht seinen Zustand nachvollziehbar.

**Woran man das sieht:**

- [Ein Schlüssel, den niemand mehr kopiert]({{< relref "/journal/2026-12-18-neuaufbau-ohne-handarbeit" >}})
- [Wer überwacht die Überwachung?]({{< relref "/journal/2026-12-20-wer-ueberwacht-die-ueberwachung" >}})
- [Aktuelle Zahlen zu fruehlux]({{< relref "/fruehlux#performance" >}})

### Wie verändert KI die Softwareentwicklung? {#kontrolle}

Je mehr Implementierungsarbeit KI übernimmt, desto wichtiger werden Architektur, Spezifikation und die Überprüfbarkeit der Ergebnisse.

Bei Attention Matters beschäftige ich mich deshalb mit der Aufteilung dieser Aufgaben auf spezialisierte Agenten. Ein Architekturagent gleicht Architekturentscheidungen mit ihrer Umsetzung ab. In einer eigenen Testumgebung untersuche ich zudem, wie ein unabhängiger Prüfagent mit einem anderen Sprachmodell Fehler in KI-generiertem Code erkennen kann.

**Woran man das sieht:**

- [Vom Handwerker zum Architekten]({{< relref "/journal/2026-12-04-architektenrolle" >}})
- [Wer entscheidet was (ADR-0013)](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)

## Wie kommt eine Software erfolgreich im Unternehmen an? {#einfuehrung}

Komplexe Software erfolgreich zum Kunden zu bringen, ist der Kern meiner beruflichen Arbeit. Erfolg bedeutet für mich, dass die Menschen beim Kunden ihre Ziele mit der Software erreichen. Gerade bei SaaS entscheidet dieser Nutzen auch darüber, ob ein Kunde dem Anbieter langfristig erhalten bleibt.

Bei der weltweiten Einführung einer SaaS-Plattform bei einer globalen Spedition lag eine wesentliche Herausforderung darin, das Vertrauen der Mitarbeitenden in die digital aufbereiteten Frachtraten zu gewinnen. Deshalb haben die regionalen Niederlassungen die Raten bereits vor dem Go-live geprüft und abgenommen. Das ermöglichte eine schnelle Nutzung der Plattform und die Erreichung des Kundenziels: internationale Frachtangebote in Sekunden statt in Tagen.

**Woran man das sieht:**

- [Mehr zu meiner Rolle]({{< relref "/ueber-mich#erfahrung" >}})
