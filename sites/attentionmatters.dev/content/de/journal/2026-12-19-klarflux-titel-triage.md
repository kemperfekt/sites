---
title: "Kann eine KI eine Stelle nach ihrem Titel beurteilen?"
description: "Warum klarflux Stellenanzeigen ohne Text nicht mehr von der KI bewerten lässt: Ein Verbot im Prompt hielt das kleine Modell nicht ein, jetzt erzwingt es der Code, und eine Titel-Triage mit Human in the Loop entscheidet."
date: 2026-12-19
publishDate: 2026-12-27T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "guardrails", "human-in-the-loop", "prompt", "triage"]
---

## Kontext

klarflux findet Stellenanzeigen und lässt eine KI einschätzen, ob die Rolle zu mir passt. Manche Quellen liefern aber nur den Titel, etwa E-Mail-Alerts von Jobbörsen, und den Text der Anzeige findet klarflux nicht immer. Eine Woche Laufprotokolle zeigte, dass die KI solche Stellen trotzdem bewertet und viele davon aussortiert hatte, darunter auch Rollen, die laut meinem Suchprofil gut passen.

Das ist, als würde man ein Buch nach seinem Umschlag beurteilen. Der Prompt verbot das sogar ausdrücklich: Aus dem Titel allein sollte die KI keine Anforderungen ableiten. Das kleine Modell hielt sich nur nicht daran.

## Vorgehen

Zuerst haben wir den Fehler nicht im Prompt gesucht, sondern in der Aufteilung der Arbeit. Bei klarflux gilt der Grundsatz, dass feste Abläufe in den Code gehören und Prompts nur das Urteil liefern. Ob eine Anzeige Text hat, ist keine Urteilsfrage, und deshalb entscheidet jetzt der Code: Eine Stelle ohne Text bekommt nie eine Bewertung von der KI.

Weil das ein Verhalten ändert, das ich als Nutzer sehe, haben wir zuerst die Spezifikation angepasst, und ich habe sie freigegeben. Danach durchläuft eine Stelle ohne Text erst die festen Regeln, etwa für Ort, Erfahrungsstufe und Ausschlusskriterien. Was übrig bleibt, landet in einer täglichen Titel-Triage, in der ich selbst entscheide. Die Auswahl ist dieselbe wie auf den Karten für normale Stellen: aussortieren, erst nachfragen oder bewerben. Jede Entscheidung wird gespeichert, und wiederkehrende Muster schlägt klarflux einmal im Monat als neue feste Regel vor.

Einmalig haben wir außerdem alle Stellen der letzten 14 Tage, die nur nach Titel bewertet worden waren, in die Triage zurückgeholt.

## Ergebnis

Eine neue Kennzahl im Laufprotokoll zählt Stellen, die ohne Text bewertet wurden. Ihr Ziel ist null, und jeder andere Wert gilt als Fehler im Lauf. Die KI sortiert damit keine Stelle mehr allein nach ihrem Titel aus, und über die Grenzfälle entscheide ich.

An einer Stelle hinkt das Bild vom Buch: Wer in der Bibliothek steht, kann das Buch aufschlagen. klarflux hat oft keinen Text, den es aufschlagen könnte. Deshalb versucht es weiter, den Text zu finden, und erst wenn das gelingt, darf die KI urteilen.

Was ich daraus mitnehme: Ein Verbot im Prompt ist eine Bitte, keine Garantie, besonders bei kleinen Modellen. Guardrails gehören in den Code, und wo die Informationen für ein Urteil fehlen, ist Human in the Loop mit gespeicherten Entscheidungen der bessere Weg, weil daraus mit der Zeit feste Regeln werden.
