---
title: "Aussortieren, was ich ohnehin ablehne"
date: 2026-12-09
draft: false
projects: ["klarflux"]
tags: ["klarflux", "schattenmodus", "llm", "jobsuche"]
---

klarflux legt mir jeden Tag eine Shortlist mit Stellen vor. Am 9. Dezember habe ich bei
der Durchsicht alle neuen Einträge abgelehnt, und etwa die Hälfte aus Gründen, die das
System eigentlich schon kannte. Seitdem sortiert klarflux solche Stellen selbst aus,
nachdem es das zwei Tage lang nur im Hintergrund geübt hatte.

## Kontext

Ich pflege in klarflux eine Liste meiner No-Gos, also Bedingungen, unter denen ich eine
Stelle nicht annehme, zum Beispiel viel Reisen oder zu viele Tage im Büro. Seit dem
Post-Mortem vom 7. Dezember gab es dafür eine Prüfung, die Muss-Kriterien einer Anzeige
mit diesen No-Gos abgleicht. Sie lief aber bewusst im Schattenmodus: Sie hat ihre
Ergebnisse aufgeschrieben, ohne etwas an der Shortlist zu ändern. So konnte ich sehen,
wie gut sie urteilt, bevor sie mir etwas wegnimmt.

## Vorgehen

Die Prüfung ist zweigeteilt. Ein kleines Sprachmodell liest aus der Anzeige nur die
Fakten heraus, etwa Reiseanteil oder Arbeitsort, und bekommt meine No-Gos dabei gar
nicht zu sehen. Den eigentlichen Vergleich macht danach normaler Code, nachvollziehbar
und testbar. Im Schattenmodus wurde jedes Ergebnis mit meinen früheren Entscheidungen
abgeglichen, und die wichtigste Zahl war: Wie oft meldet die Prüfung einen Konflikt bei
einer Stelle, die ich behalten hatte? Die Antwort war in beiden Läufen null. Erst danach
habe ich freigegeben, dass die Prüfung den Schattenmodus verlässt.

Dazu kam eine zweite Lücke. Anzeigen aus E-Mail-Alerts, zum Beispiel von LinkedIn,
haben keinen Text, nur Titel, Arbeitgeber und Ort, und so konnte die Prüfung den
Arbeitsort nie sehen. Steht beim Ort aber „Vor Ort“ oder „Hybrid“, reicht das für den
Abgleich, und den macht wieder Code ohne Modellaufruf. Fehlt so ein Hinweis, wird nichts
aussortiert, im Zweifel bleibt die Stelle also drin. Und wenn ich eine Stelle zuletzt
ausdrücklich behalten wollte, gewinnt immer meine Entscheidung.

## Ergebnis

Stellen mit einem Konflikt verschwinden jetzt von der Shortlist, aber nicht einfach so:
Sie stehen in einer eigenen Liste mit dem Grund, warum sie aussortiert wurden. Das war
mir wichtig, weil ich einer Shortlist nur vertrauen kann, wenn ich sehe, was sie
weglässt. Die Durchsicht wird damit kürzer, und meine Aufmerksamkeit geht auf die
Stellen, bei denen sich das Nachdenken lohnt. Der Schattenmodus hat sich dabei als
gutes Muster erwiesen, um eine KI-Entscheidung erst zu messen und dann einzuschalten.
