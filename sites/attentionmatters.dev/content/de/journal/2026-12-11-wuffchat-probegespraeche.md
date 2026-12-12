---
title: "Offen für alle, mit Zaun"
description: "Wie Probegespräche, Herkunftsprüfung und ein Tagesbudget als Defense in Depth die Kosten eines öffentlichen KI-Chats begrenzen."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai", "rate-limiting"]
---

## Kontext

Ein Chat ohne Anmeldung ist schnell gebaut, seine Rechnung allerdings auch. Bis zum 11. Dezember war WuffChat nur mit meinem GitHub-Konto erreichbar. Damit jeder ihn auf app.wuffchat.de ausprobieren kann, musste vorher klar sein, was das kosten kann. Die erste Nachricht eines Gesprächs kostet etwa 4,5 Cent, weil das Wissen dann noch nicht im Cache liegt, jede weitere unter einem Cent. Ein Skript, das die ganze Nacht chattet, könnte trotzdem eine spürbare Rechnung erzeugen.

## Vorgehen

Wir haben deshalb mehrere Schutzschichten hintereinander gelegt, in der Security heißt das Defense in Depth. Die erste Version hatte ein Probegespräch pro Besucher, ein Tagesbudget und höchstens zehn Nachrichten pro Gespräch. Nach meinem Feedback wurden daraus zwei Probegespräche, gezählt über ein Cookie und über die IP-Adresse, die nur als gesalzener Hash im Arbeitsspeicher liegt.

Gegen Bots habe ich mich für eine Herkunftsprüfung entschieden und gegen eine Rechenaufgabe im Browser: Der Chat antwortet nur auf Anfragen von der eigenen Seite, und Suchmaschinen sollen ihn nicht aufnehmen. Danach hat fruehlux den Chat ohne Anmeldung freigegeben.

## Ergebnis

Seit dem Mittag des 11. Dezember ist WuffChat öffentlich. Sind die zwei Probegespräche aufgebraucht, erscheint ein Hinweis mit meiner E-Mail-Adresse. Die harte Grenze ist ein Tagesbudget von 50 Cent, berechnet aus dem tatsächlichen Verbrauch, den OpenAI meldet, und darunter liegt noch das Limit im OpenAI-Konto.

Bewusst in Kauf genommen haben wir drei Lücken: Die Zähler beginnen nach einem Deployment wieder bei null, ein ferngesteuerter Browser besteht die Herkunftsprüfung, und Menschen hinter derselben IP-Adresse teilen sich ihre Probegespräche. Gegen all das hilft am Ende das Budget.

**Was ich daraus mitnehme:** Bei einem öffentlichen LLM-Endpunkt ist das Kostenrisiko die eigentliche Angriffsfläche. Defense in Depth aus Rate Limiting, Origin-Prüfung und einem harten Tagesbudget auf Basis des gemeldeten Token-Verbrauchs ist einfacher als perfekte Bot-Erkennung, solange die letzte Schicht verlässlich hält.
