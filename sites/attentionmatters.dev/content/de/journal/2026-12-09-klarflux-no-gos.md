---
title: "Erst mit Fahrlehrer, dann allein"
description: "Wie ein No-Go-Filter in klarflux erst im Schattenmodus gemessen und dann eingeschaltet wurde, mit LLM-Extraktion und Regeln im Code."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "jobsuche"]
---

## Kontext

Eine KI sollte mir erst dann etwas wegnehmen, wenn ich gesehen habe, wie gut sie urteilt. Am 9. Dezember habe ich bei der Durchsicht der Shortlist alle neuen Einträge abgelehnt, etwa die Hälfte aus Gründen, die klarflux eigentlich kannte. Ich pflege dort eine Liste von Ausschlusskriterien, meine No-Gos, und seit dem 7. Dezember gab es eine Prüfung, die Muss-Kriterien einer Anzeige damit abgleicht. Sie lief aber bewusst im {{< g "shadow-mode" >}}Schattenmodus{{< /g >}}: Sie schrieb ihre Ergebnisse auf, ohne die Shortlist zu ändern. Das ist wie bei einem Fahrschüler, der zuerst neben dem Fahrlehrer mitfährt und an jeder Kreuzung sagt, was er tun würde. Ans Steuer darf er erst, wenn seine Antworten stimmen.

## Vorgehen

Die Prüfung ist zweigeteilt. Ein kleines Sprachmodell liest aus der Anzeige nur Fakten wie Reiseanteil oder Arbeitsort heraus und bekommt meine No-Gos dabei gar nicht zu sehen. Den Vergleich macht danach normaler Code, nachvollziehbar und testbar.

Im Schattenmodus haben wir jedes Ergebnis mit meinen früheren Entscheidungen abgeglichen. Die wichtigste Zahl war: Wie oft meldet die Prüfung einen Konflikt bei einer Stelle, die ich behalten hatte? In beiden Läufen war die Antwort null, und erst danach habe ich die Prüfung eingeschaltet.

Eine zweite Lücke betraf Anzeigen aus E-Mail-Alerts, etwa von LinkedIn, die nur Titel, Arbeitgeber und Ort haben. Steht beim Ort „Vor Ort“ oder „Hybrid“, reicht das für den Abgleich, und den macht wieder Code ohne Modellaufruf. Diese Regel haben wir vorab in einem Probelauf geprüft. Fehlt so ein Hinweis, bleibt die Stelle im Zweifel drin, und wenn ich eine Stelle zuletzt ausdrücklich behalten wollte, gewinnt immer meine Entscheidung.

## Ergebnis

Stellen mit Konflikt verschwinden jetzt von der Shortlist, aber nicht spurlos: Sie stehen in einer eigenen Liste mit dem Grund. Einer Shortlist kann ich nur vertrauen, wenn ich sehe, was sie weglässt. Die Durchsicht soll dadurch kürzer werden, damit meine Aufmerksamkeit auf die Stellen geht, bei denen sich Nachdenken lohnt.

Das Modell lernt dabei nicht dazu. Gemessen wird nur, ob ich der Prüfung trauen kann.

**Was ich daraus mitnehme:** Ein Shadow Mode, in dem eine KI-Entscheidung erst protokolliert und gegen echte menschliche Entscheidungen gemessen wird, senkt das Risiko beim Einschalten. Die Trennung von LLM-Extraktion und deterministischer Regel im Code macht die Entscheidung testbar, und die Falsch-Positiv-Rate ist dabei die Kennzahl, die zählt.
