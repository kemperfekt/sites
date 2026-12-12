---
title: "Zwei Probegespräche und ein Tagesbudget"
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai"]
---

## Kontext

Bis heute war der Chat nur mit meinem GitHub-Konto erreichbar. Damit ihn jeder ohne
Anmeldung auf app.wuffchat.de ausprobieren kann, musste vorher klar sein, was das
kosten kann. Die erste Nachricht eines Gesprächs kostet etwa 4,5 Cent, weil das ganze
Wissen dann noch nicht im Cache liegt, jede weitere unter einem Cent, also etwa 7 Cent
für ein Gespräch mit fünf Nachrichten. Ein Skript, das die ganze Nacht chattet, könnte
trotzdem eine spürbare Rechnung erzeugen.

## Vorgehen

Wir haben mehrere Schutzschichten hintereinander gelegt, in der Security heißt das
Defense in Depth. Die erste Version hatte ein Probegespräch pro Besucher, ein
Tagesbudget und höchstens zehn Nachrichten pro Gespräch. Nach meinem Feedback wurden
daraus zwei Probegespräche, gezählt über ein Cookie und über die IP-Adresse, die nur
als gesalzener Hash im Arbeitsspeicher liegt. Gegen Bots habe ich mich für eine
Herkunftsprüfung entschieden und gegen eine Rechenaufgabe im Browser: Der Chat
antwortet nur auf Anfragen von der eigenen Seite, und Suchmaschinen sollen ihn nicht
aufnehmen. Danach hat fruehlux den Chat ohne Anmeldung freigegeben.

## Ergebnis

Seit heute Mittag ist WuffChat öffentlich erreichbar. Sind die zwei Probegespräche
aufgebraucht, erscheint ein Hinweis mit meiner E-Mail-Adresse, auf Deutsch oder
Englisch je nach Browsersprache. Die harte Grenze ist das Tagesbudget von 50 Cent,
berechnet aus dem tatsächlichen Verbrauch, den OpenAI meldet, und darunter liegt noch
das Limit im OpenAI-Konto. Bewusst in Kauf genommen haben wir, dass die Zähler nach
einem Deployment wieder bei null beginnen, dass ein ferngesteuerter Browser die
Herkunftsprüfung besteht und dass sich Menschen hinter derselben IP-Adresse ihre
Probegespräche teilen. Gegen all das hilft am Ende das Budget.
