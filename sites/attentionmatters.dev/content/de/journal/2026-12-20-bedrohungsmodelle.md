---
title: "Wie findet man die Schwachstellen im eigenen System?"
description: "Wie wir für fruehlux, WuffChat und klarflux Bedrohungsmodelle nach STRIDE erstellt haben, mit Datenflüssen und Vertrauensgrenzen, und warum offene Schwachstellen nicht in öffentliche Repositories gehören."
date: 2026-12-20
publishDate: 2026-12-25T00:00:00+01:00
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["security", "threat-modeling", "stride", "owasp", "llm", "claude-code", "open-source"]
---

## Kontext

Sicherheitsmaßnahmen gab es in allen Projekten, aber verstreut: hier eine Tabelle, dort ein {{< g "adr" >}}ADR{{< /g >}}, anderswo eine Regel in der Pipeline. Ob etwas fehlt, ließ sich so kaum sagen. Dazu kommt, dass die Repositories von fruehlux, WuffChat und klarflux öffentlich sind und jeder mitlesen kann.

Die Polizei bietet für Wohnungen eine Einbruchschutzberatung an. Dabei geht jemand einmal ums Haus, notiert jede Tür und jedes Fenster und fragt bei jedem: Wie käme man hier hinein, und was hält einen davon ab? Genau das ist ein {{< g "threat-modeling" >}}Bedrohungsmodell{{< /g >}}, im Englischen Threat Model.

## Vorgehen

Zuerst haben wir für alle Projekte einen gemeinsamen Standard festgelegt. Jedes Modell beginnt mit einem Datenflussdiagramm: Welche Daten fließen wohin, und wo überqueren sie eine Vertrauensgrenze, etwa vom Internet in den Cluster oder von der Pipeline zu AWS? Das sind die Türen und Fenster. Für jede davon gehen wir die sechs Kategorien von STRIDE durch, einer verbreiteten Methode von Microsoft: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service und Elevation of Privilege. Zu jeder Bedrohung stehen das Risiko, die Maßnahme und ein Nachweis, dass die Maßnahme wirklich gebaut ist.

fruehlux ist das Basismodell mit 16 Datenflüssen und 24 Bedrohungen. WuffChat baut darauf auf und ergänzt nur die eigenen Flüsse, dazu die OWASP Top 10 for LLM Applications, die typische Angriffe auf Sprachmodelle wie {{< g "prompt-injection" >}}Prompt Injection{{< /g >}} beschreiben. klarflux hat seine bisherige Sicherheitsseite in das neue Format überführt.

Bei der Arbeit ist uns ein Fehler passiert: In einem öffentlichen Issue standen kurz Details zu einer offenen Schwachstelle. Im Bild der Beratung hätten wir den Zettel mit dem offenen Kellerfenster an die Haustür gehängt. Seitdem gilt in allen Repositories eine feste Regel: Offene Schwachstellen werden nur privat verfolgt, öffentlich steht „open risk, tracked privately“. Damit die Regel nicht vergessen wird, haben wir sie als Hook in Claude Code gebaut. Er hält jeden öffentlichen Text mit Sicherheitsbegriffen an, bis ich entschieden habe.

## Ergebnis

Alle drei Projekte haben jetzt ein Bedrohungsmodell im selben Format, und die offenen Punkte stehen in einer privaten Liste, ein Issue pro Risiko. Einige davon haben wir inzwischen geschlossen.

An einer Stelle hinkt das Bild: Ein Haus baut man nicht jede Woche um. Ein Softwaresystem schon, deshalb gehört die Prüfung des Modells zu jedem Pull Request, der eine Vertrauensgrenze, einen neuen Dienst oder einen neuen Zugriffsweg bringt. Der Hook ist außerdem eine einfache Stichwortsuche. Er übersieht Schwachstellen, die mit anderen Worten beschrieben sind, und hält mitunter auch harmlose Texte an.

Was ich daraus mitnehme: Threat Modeling nach STRIDE wird handhabbar, wenn man an den Vertrauensgrenzen eines Datenflussdiagramms entlanggeht und jede Maßnahme mit einem Nachweis belegt. Wer öffentlich entwickelt, braucht zusätzlich einen festen Weg für offene Schwachstellen: privat verfolgen, erst beheben, dann darüber schreiben, und eine SECURITY.md, die anderen den Meldeweg zeigt.
