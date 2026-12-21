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

Eine KI sollte mir erst dann etwas wegnehmen, wenn ich gesehen habe, wie gut sie urteilt. Am 9. Dezember habe ich bei der Durchsicht der Shortlist alle neuen Einträge abgelehnt, etwa die Hälfte aus Gründen, die klarflux eigentlich kannte. Ich pflege dort eine Liste meiner No-Gos, zum Beispiel viel Reisen oder zu viele Tage im Büro, und seit dem 7. Dezember gab es eine Prüfung, die Muss-Kriterien einer Anzeige damit abgleicht. Sie lief aber bewusst im Schattenmodus: Sie schrieb ihre Ergebnisse auf, ohne die Shortlist zu ändern. Das ist wie die Fahrschule mit Doppelpedal: Der Schüler fährt, aber der Fahrlehrer kann jederzeit bremsen, und allein fährt erst, wer gezeigt hat, dass er es kann.

## Vorgehen

Die Prüfung ist zweigeteilt. Ein kleines Sprachmodell liest aus der Anzeige nur Fakten wie Reiseanteil oder Arbeitsort heraus und bekommt meine No-Gos dabei gar nicht zu sehen. Den Vergleich macht danach normaler Code, nachvollziehbar und testbar.

Im Schattenmodus haben wir jedes Ergebnis mit meinen früheren Entscheidungen abgeglichen. Die wichtigste Zahl war: Wie oft meldet die Prüfung einen Konflikt bei einer Stelle, die ich behalten hatte? In beiden Läufen war die Antwort null, und erst danach habe ich die Prüfung eingeschaltet.

Eine zweite Lücke betraf Anzeigen aus E-Mail-Alerts, etwa von LinkedIn, die nur Titel, Arbeitgeber und Ort haben. Steht beim Ort „Vor Ort“ oder „Hybrid“, reicht das für den Abgleich, und den macht wieder Code ohne Modellaufruf. Fehlt so ein Hinweis, bleibt die Stelle im Zweifel drin, und wenn ich eine Stelle zuletzt ausdrücklich behalten wollte, gewinnt immer meine Entscheidung.

## Ergebnis

Stellen mit Konflikt verschwinden jetzt von der Shortlist, aber nicht spurlos: Sie stehen in einer eigenen Liste mit dem Grund. Einer Shortlist kann ich nur vertrauen, wenn ich sehe, was sie weglässt. Die Durchsicht wird kürzer, und meine Aufmerksamkeit geht auf die Stellen, bei denen sich Nachdenken lohnt.

An einer Stelle hinkt das Bild von der Fahrschule: Ein Fahrschüler lernt mit jeder Stunde dazu. Das Modell lernt nicht, gemessen wird nur, ob ich seinem Urteil trauen kann.

**Was ich daraus mitnehme:** Ein Shadow Mode, in dem eine KI-Entscheidung erst protokolliert und gegen echte menschliche Entscheidungen gemessen wird, ist ein sicherer Weg zum Einschalten. Die Trennung von LLM-Extraktion und deterministischer Regel im Code macht die Entscheidung testbar, und die Falsch-Positiv-Rate ist dabei die Kennzahl, die zählt.
