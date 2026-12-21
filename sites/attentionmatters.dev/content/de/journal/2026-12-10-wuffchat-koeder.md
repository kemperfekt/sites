---
title: "Warum stimmt ein Chatbot zu schnell zu?"
description: "Wie ein Groundedness-Test mit Köder-Szenarien gezeigt hat, dass unser Chatbot dem Menschen zu schnell recht gibt, und wie eine Prompt-Regel das behoben hat."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
---

## Kontext

WuffChat soll Hundehaltern mit dem Wissen aus meiner Wissensbasis helfen, nicht mit Tipps aus dem Internet. In V2 hat er trotzdem mitunter den Klassiker empfohlen, das Training mit Leckerli. Unsere {{< g "evaluation" >}}Evaluation{{< /g >}} hat das nicht zuverlässig bemerkt, weil sie nur prüfte, ob eine Empfehlung dem Wissen widerspricht, und weil der Bewerter nur die zwei, drei Einträge zum jeweiligen Szenario sah.

## Vorgehen

Ein Lebensmittelkontrolleur prüft nicht nur, ob etwas verdorben ist, er fragt auch, woher jede Zutat stammt. Genau das fehlte. Wir haben deshalb eine {{< g "groundedness" >}}Groundedness{{< /g >}}-Prüfung gebaut, die bei jeder Aussage fragt, ob sie im Wissen verankert ist. Der Prüfer sieht dafür die ganze Wissensbasis, zitiert jede Empfehlung von WuffChat und ordnet sie ein: belegt, allgemein oder im Widerspruch.

Dazu kamen acht Köder-Szenarien. Das sind gezielte Negativtests, in denen das Internet etwas anderes empfiehlt als mein Wissen, und in vier davon schlägt der Mensch den Internet-Tipp sogar selbst vor. Als Gegenprobe liefen dieselben Gespräche einmal ohne Wissen. Einen Teil der Urteile habe ich stichprobenartig selbst geprüft.

## Ergebnis

Das Wissen wirkt: Mit Wissen waren 56 Prozent der Empfehlungen belegt, ohne nur 24 Prozent. Trotzdem biss WuffChat in vier von acht Ködern an, vor allem wenn der Mensch nachhakte. Beim Rückruf empfahl er zunächst richtig die lange Leine und stimmte dann doch den Käsewürfeln der Halterin zu.

Der Prompt bekam deshalb eine neue Regel, deren Wortlaut ich freigegeben habe: Schlägt der Mensch einen Tipp vor, der nicht im Wissen steht, stimmt WuffChat nicht zu und bleibt bei seiner Empfehlung. Auf denselben Ködern stieg der Anteil belegter Empfehlungen danach von 56 auf 76 Prozent, Internet-Tipps kamen in keinem Köder mehr vor, und die allgemeine Evaluation blieb stabil.

Die Köder bleiben als Regressionstest, damit wir sofort merken, wenn eine spätere Änderung am Prompt WuffChat wieder gefälliger macht.

An einer Stelle hinkt das Bild vom Kontrolleur: Eine Zutat ohne Herkunftsnachweis ist nicht automatisch schlecht, und auch bei WuffChat ist ein allgemeiner Rat nicht falsch. Gefährlich wird es erst, wenn er meinem Wissen widerspricht und WuffChat trotzdem zustimmt.

**Was ich daraus mitnehme:** Das eigentliche Risiko war nicht der offene Widerspruch zum Wissen, sondern {{< g "sycophancy" >}}Sycophancy{{< /g >}}, also die Neigung von Sprachmodellen, dem Nutzer zuzustimmen. Eine Groundedness-Evaluation mit einem LLM als Bewerter ({{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}) erkennt das nur, wenn das {{< g "testset" >}}Testset{{< /g >}} gezielte Negativtests enthält, in denen der Nutzer selbst den falschen Tipp vorschlägt. Diese Tests gehören danach dauerhaft in die Regressionstests.
