---
title: "Klingt das nach mir?"
description: "Wie ein Tone of Voice aus ohne KI verfassten Texten dafür sorgt, dass KI-gestützte Blogbeiträge nach ihrem Autor klingen."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["Attention Matters"]
tags: ["attention-matters", "ki", "llm", "tone-of-voice", "schreiben"]
---

Attention matters heißt für mich auch, bewusst zu entscheiden, womit ich meine Zeit verbringe. Jeden Journal-Beitrag selbst zu schreiben, kostet Stunden, die mir für die Entwicklung meiner Projekte fehlen. Deshalb entstehen die Beiträge mit KI, und damit sie trotzdem nach mir klingen, haben wir einen Tone of Voice festgelegt.

## Kontext

Die Idee war einfach: In den Chats, in denen wir gemeinsam Code entwickeln, in den PRs, den {{< g "adr" >}}ADRs{{< /g >}} und im Repository steht alles, was passiert ist. Daraus lassen sich die interessanten Momente zuverlässig herausfinden, und Claude schreibt zu jedem Moment einen Beitrag nach einer festen Struktur. Ich habe ausgewählt und jeden Beitrag einzeln freigegeben.

Das hat funktioniert, aber nur zur Hälfte. Die Beiträge waren inhaltlich korrekt, klangen aber mechanisch und nicht nach mir. Für mich ist der Stil Teil meiner Identität, auch wenn Auffindbarkeit und Relevanz wichtiger bleiben.

## Vorgehen

Zuerst haben wir nach Texten gesucht, die ich sicher ohne KI verfasst habe. Das war schwieriger als gedacht, denn viele Mails und Dokumente der letzten Jahre waren schon KI-gestützt, und verlässlich waren erst ältere Texte. Dabei kam eine Überraschung heraus: Mein geschriebener Stil ist ein anderer als mein gesprochener, und bisher hatten wir uns an meinem Diktat orientiert.

Ein Restaurator, der ein Gemälde ergänzt, studiert zuerst die Pinselführung des Malers, nicht das Motiv. Aus den ohne KI verfassten Texten haben wir genauso nur die Form übernommen, also Aufbau, Satzbau, Bilder und Wortwahl, nie den Inhalt. Daraus entstand ein Leitfaden mit Regeln, einer Liste typischer KI-Floskeln und einem eigenen Prüfschritt, der nach dem Schreiben fragt: Klingt das nach mir?

Dann kamen drei Proben an echten Beiträgen, jeweils vorher und nachher. Jede Stelle, die ich markiert habe, wurde zu einer neuen Regel. Die erste Fassung war zu abgehackt, ein Verb war missverständlich, Fachbegriffe im Titel schreckten ab, und „ich“ und „wir“ waren nicht sauber getrennt.

## Ergebnis

Die Beiträge sind jetzt kürzer und erzählen genau einen Moment. Der Titel macht neugierig, ohne Fachbegriff, und am Ende steht eine Lehre, die dem Leser etwas bringt. „Ich“ bin ich, „wir“ sind Claude und ich. Einzelne Freigaben braucht es seitdem nicht mehr: Claude schreibt und prüft jeden Beitrag nach dem Leitfaden, und ich markiere im Nachhinein, was nicht nach mir klingt. So bleibt der Leitfaden lebendig, denn er wächst mit jeder Markierung, und meine Zeit geht wieder in die Projekte.

An einer Stelle hinkt das Bild vom Restaurator: Der Maler kann nicht mehr widersprechen. Ich kann es, und jede meiner Markierungen macht den Leitfaden genauer.

**Was ich daraus mitnehme:** Ein LLM trifft einen persönlichen Tone of Voice nur, wenn er aus authentischen, ohne KI verfassten Texten abgeleitet und als überprüfbare Regeln festgehalten wird. Ein vom Schreiben getrennter Review-Schritt und ein Human-in-the-Loop-Feedback, das jede Abweichung in eine neue Regel übersetzt, wirken dabei mehr als jeder einzelne Prompt.
