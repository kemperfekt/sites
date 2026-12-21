---
title: "Woran erkennt man, dass man mit einer KI spricht?"
description: "Wie WuffChat die Transparenzpflicht aus Art. 50 EU AI Act erfüllt und prüft: ein KI-Hinweis im Chat, ein Test im Repository und eine Blackbox-Probe im Monitoring, die jede Minute nachschaut."
date: 2026-12-21
publishDate: 2026-12-23T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "eu-ai-act", "transparenz", "compliance", "monitoring", "prometheus", "synthetic-monitoring"]
---

## Kontext

Wer mit einem Chatbot spricht, soll wissen, dass auf der anderen Seite kein Mensch sitzt. So verlangt es die Transparenzpflicht in Art. 50 des EU AI Act. Bei WuffChat ist das besonders wichtig, weil Balu als Hund aus seiner eigenen Sicht erzählt und weil es dabei mitunter auch um die Gesundheit eines Tieres geht.

Ein Hinweis, der einmal eingebaut ist, kann allerdings genauso wieder verschwinden, etwa durch eine neue Version der Seite. Es ist wie mit dem Schild am Notausgang: Es reicht nicht, dass es beim Einzug hing, jemand muss regelmäßig nachsehen, ob es noch da ist.

## Vorgehen

Zuerst haben wir den Hinweis selbst gebaut. Unter dem Kopf des Chats, noch vor der ersten Nachricht, steht jetzt: „Balu ist eine KI und kein Mensch. Seine Antworten ersetzen keinen Besuch beim Tierarzt.“ Den Wortlaut habe ich freigegeben.

Danach haben wir an zwei Stellen nachgesehen, ob das Schild hängt. Ein Test im Repository prüft vor jedem Release, dass die ausgelieferte Seite den Satz „Balu ist eine KI“ vor dem Chatbereich enthält. Im Betrieb lädt ein Blackbox Exporter, der von außen auf die Seite schaut wie ein Besucher, regelmäßig die echte Seite und sucht denselben Satz. Fehlt er länger als 30 Minuten, kommt ein Alarm auf mein Handy. Das nennt man Synthetic Monitoring: Ein Programm spielt den Besucher und prüft, was er sehen würde.

Beim ersten Entwurf kam der Rundgang alle 15 Minuten. Prometheus, das die Ergebnisse speichert, behandelt einen Messwert aber nach fünf Minuten ohne neue Messung als verschwunden. Im Bild heißt das: Der Eintrag im Prüfbuch gilt nur fünf Minuten, der Rundgang kommt aber nur alle fünfzehn. Dazwischen sieht das Prüfbuch leer aus, und weil die Regel ein leeres Prüfbuch absichtlich als Alarm wertet, hätte sie auch dann gemeldet, wenn das Schild hing. Deshalb prüft die Probe jetzt jede Minute.

## Ergebnis

Der Hinweis steht im Chat, und zwei Prüfungen halten ihn dort: der Test vor dem Release und die Probe im Betrieb. Ob der Hinweis da ist, gehört außerdem zu den öffentlichen Kennzahlen von WuffChat. Die Probe lädt nur die statische Seite und startet kein Gespräch, sie zählt also auch nicht gegen die Probegespräche der Besucher.

An einer Stelle hinkt das Bild vom Notausgang: Ein Schild prüft man, weil es herunterfallen kann. Hier verschwindet ein Hinweis nur durch eine Änderung im Code, und genau die fängt meist schon der Test ab. Die Probe ist das zweite Netz für alles, was zwischen Repository und Betrieb passiert.

Was ich daraus mitnehme: Eine Pflicht aus der Regulierung wird erst dann verlässlich, wenn sie als Test und als Synthetic Monitoring geprüft wird. Und wenn eine Alarmregel fehlende Daten als Fehler wertet, muss die Probe öfter laufen, als Prometheus einen Messwert als aktuell betrachtet.
