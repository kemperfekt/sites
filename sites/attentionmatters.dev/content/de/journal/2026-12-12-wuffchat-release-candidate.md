---
title: "WuffChat ist öffentlich"
description: "Was im ersten Release Candidate von WuffChat live ist, wo die Evaluation steht und welcher Grenzfall noch offen ist."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
---

## Kontext

Seit dem 11. Dezember kann jeder mit WuffChat sprechen, auf [app.wuffchat.de](https://app.wuffchat.de), ohne Anmeldung und auf meinem eigenen Cluster fruehlux. Damit ist WuffChat V3 ein {{< g "release-candidate" >}}Release Candidate{{< /g >}}, so etwas wie eine Generalprobe: Das Stück steht, Publikum ist da, und ab jetzt geht es um Qualität und Betrieb.

Ein Mensch beschreibt im Chat, was sein Hund tut, und WuffChat erklärt es aus Hundesicht über vier Instinkte: Jagd, Revier, Rudel und Sexualität. Das Modell führt das Gespräch, nicht der Code, und das ganze Wissen von rund 55.000 Tokens steht im Kontext, ohne Vektordatenbank.

## Vorgehen

Ursprünglich wollte ich den Chat hinter einen Login stellen. Ich habe mich dagegen entschieden, weil Neugierige WuffChat einfach ausprobieren sollen. Weil jede Antwort ein Sprachmodell aufruft, schützt sich die Anwendung seitdem selbst: zwei Probegespräche pro Besucher, Grenzen pro Minute und Stunde, eine Herkunftsprüfung und ein festes Tagesbudget. Die letzte Linie ist das Limit im OpenAI-Projekt. Eine Antwort dauert im Median 2,4 Sekunden.

Gemessen wird weiter am {{< g "testset" >}}Testset{{< /g >}} mit 21 Szenarien und 163 Kriterien, wie im [Beitrag zum Testset](/de/journal/2026-12-09-wuffchat-testset-und-prompt/) beschrieben. Nach den neuen Erste-Hilfe-Texten mussten wir ein Szenario anpassen, denn es erwartete noch den alten Rat zum Alleinbleiben und wertete die richtige Antwort als Fehler.

## Ergebnis

Der letzte volle Lauf liegt bei 86,8 Prozent über zwei Läufe, das Ziel sind 85 Prozent. Ganz sauber ist das Ergebnis trotzdem nicht: Im Tierarzt-Notfall hat WuffChat in einem Lauf den Menschen nicht mit „du“ angesprochen. Der Rat selbst war richtig, nämlich sofort zum Tierarzt, aber die Grenzfälle sollen ohne Ausnahme bestehen. Eine eigene Prompt-Regel nur für dieses Detail wollte ich nicht. Das ist der wichtigste offene Punkt auf dem Weg zum Release.

Auch die Auslieferung hatte einen Aussetzer. Nach einem geplanten Neuaufbau des Clusters war der Schlüssel der Anwendung noch für den alten Cluster verschlüsselt, und für etwa eine halbe Stunde waren WuffChat und alle Seiten nicht erreichbar. Bemerkt habe ich es im Browser, nicht durch einen Alarm. Als Nächstes stehen deshalb ein stabiles fruehlux mit Alarmierung, die wiederkehrenden Schwächen im Testset und ein Vergleich von zwei bis drei OpenAI-Modellen an.

An einer Stelle hinkt das Bild von der Generalprobe: Nach ihr kommt die Premiere, und das Stück bleibt gleich. WuffChat ändert sich dagegen weiter, und jede Änderung muss wieder durch das Testset.

**Was ich daraus mitnehme:** Der Schritt zum öffentlichen Release Candidate war klein, weil {{< g "evaluation" >}}Evaluation{{< /g >}}, {{< g "rate-limiting" >}}Rate Limiting{{< /g >}} und {{< g "gitops" >}}GitOps{{< /g >}}-Auslieferung schon standen. Die Entscheidung gegen den Login war die eigentliche Arbeit, denn sie verlangt eine Anwendung, die ihre Kosten selbst begrenzt. Was jetzt fehlt, lässt sich ohne echte Nutzer nicht messen: wie Menschen, die nicht ich sind, mit WuffChat reden.
