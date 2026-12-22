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

Ein Chat ohne Anmeldung ist schnell gebaut, kann aber ebenso schnell eine hohe Rechnung verursachen. Bis zum 11. Dezember war WuffChat nicht öffentlich erreichbar, geplant war ein Login nur für mich. Damit jeder ihn auf app.wuffchat.de ausprobieren kann, musste vorher klar sein, was das kosten kann. Jede Nachricht ruft ein Sprachmodell auf, und ein Skript, das die ganze Nacht chattet, könnte eine spürbare Rechnung erzeugen.

## Vorgehen

Ein Freibad löst dasselbe Problem mit Kasse, Drehkreuz und Bademeister, und keine Schicht muss alles allein schaffen. Wir haben deshalb mehrere Schutzschichten hintereinander gelegt, in der Security heißt das {{< g "defense-in-depth" >}}Defense in Depth{{< /g >}}. Die erste Version hatte ein Probegespräch pro Besucher, ein Tagesbudget und höchstens zehn Nachrichten pro Gespräch. Nach meinem Feedback wurden daraus zwei Probegespräche, gezählt über ein Cookie und über die IP-Adresse, die nur als gesalzener Hash im Arbeitsspeicher liegt.

Gegen Bots habe ich mich für eine Herkunftsprüfung entschieden und gegen eine Rechenaufgabe im Browser: Der Chat weist Anfragen ab, die nicht erkennbar von der eigenen Seite kommen, und Suchmaschinen sollen ihn nicht aufnehmen. Danach hat fruehlux den Chat ohne Anmeldung freigegeben.

## Ergebnis

Seit dem Mittag des 11. Dezember ist WuffChat öffentlich. Sind die zwei Probegespräche aufgebraucht, erscheint ein Hinweis mit meiner E-Mail-Adresse. Die harte Grenze ist ein festes Tagesbudget, berechnet aus dem tatsächlichen Verbrauch, den OpenAI meldet, und darunter liegt noch das Limit im OpenAI-Konto.

Bewusst in Kauf genommen haben wir, dass einzelne Schichten nicht perfekt sind. Menschen hinter derselben IP-Adresse teilen sich zum Beispiel ihre Probegespräche. Was durch eine Schicht rutscht, fängt am Ende das Budget.

**Was ich daraus mitnehme:** Bei einem öffentlichen LLM-Endpunkt sind die Kosten ein zentrales Risiko. Defense in Depth aus {{< g "rate-limiting" >}}Rate Limiting{{< /g >}}, Origin-Prüfung und einem harten Tagesbudget auf Basis des gemeldeten Token-Verbrauchs ist einfacher als perfekte Bot-Erkennung, solange die letzte Schicht verlässlich hält.
