---
title: "Zwei Probegespräche und ein Tagesbudget"
date: 2026-12-11
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "kosten", "sicherheit", "openai"]
---

Seit heute kann man auf app.wuffchat.de ohne Anmeldung mit WuffChat chatten. Vorher
ging das nur mit meinem GitHub-Konto. Bevor wir den Chat geöffnet haben, musste ich mir
aber eine Frage stellen, die bei einer normalen Website gar nicht aufkommt: Was
passiert, wenn jemand sehr viel chattet?

## Jede Antwort kostet Geld

Die erste Nachricht eines Gesprächs kostet ungefähr 4,5 Cent, weil das ganze Wissen
dann noch nicht im Cache liegt, jede weitere unter einem Cent. Ein Gespräch mit fünf
Nachrichten liegt also bei etwa 7 Cent. Das ist wenig, aber ein Skript, das die ganze
Nacht chattet, könnte trotzdem eine Rechnung erzeugen, die ich nicht haben will.

## Mehrere Zäune hintereinander

In der Security nennt man das Defense in Depth, also mehrere Schutzschichten, von
denen keine allein perfekt sein muss. Jeder Besucher bekommt jetzt zwei Probegespräche mit höchstens zehn Nachrichten.
Gezählt wird über ein Cookie und zusätzlich über die IP-Adresse, die aber nur als
gesalzener Hash im Arbeitsspeicher liegt. Zuerst hatten wir nur ein Probegespräch
vorgesehen, das kam mir dann aber doch zu knapp vor. Danach erscheint ein kurzer
Hinweis mit meiner E-Mail-Adresse.

Gegen Bots hatte ich auch eine kleine Rechenaufgabe im Browser überlegt, mich dann
aber für etwas Einfacheres entschieden: Der Chat antwortet nur, wenn die Anfrage von
der eigenen Seite kommt, und Suchmaschinen sollen ihn gar nicht erst aufnehmen. Ein
ferngesteuerter Browser kommt da natürlich trotzdem durch. Deshalb gibt es als harte
Grenze ein Tagesbudget von 50 Cent, gerechnet aus dem tatsächlichen Verbrauch, den
OpenAI meldet. Ist es aufgebraucht, ruht WuffChat bis zum nächsten Tag. Und darunter liegt noch das
Ausgabenlimit in meinem OpenAI-Konto.

## Was nicht perfekt ist

Das sind bewusst in Kauf genommene Kompromisse. Die Zähler liegen nur im Arbeitsspeicher, nach jedem Deployment fangen sie also wieder
bei null an. Für eine Vorschau finde ich das vertretbar, weil das Budget trotzdem
greift. Und Menschen hinter derselben IP-Adresse, etwa in einem Büro, teilen sich ihre
Probegespräche.

## Was ich daraus mitnehme

Keiner dieser Zäune ist für sich allein dicht, aber zusammen halten sie die Kosten
berechenbar. Am meisten beruhigt mich ehrlich gesagt das Budget, weil es auch dann
greift, wenn alles andere versagt.
