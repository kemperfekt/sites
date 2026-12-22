---
title: "Content Security Policy"
description: "Was ist eine Content Security Policy? Eine Regel im Browser, die festlegt, von wo eine Seite Skripte, Bilder und Stile laden darf."
match: ["Content Security Policy"]
---

Eine Content Security Policy, kurz CSP, ist ein Header, den der Server mitschickt. Er legt fest, aus welchen Quellen der Browser Skripte, Stile, Bilder und Verbindungen zulassen darf. Alles andere blockiert der Browser, auch wenn es im HTML steht.

Das ist wie eine Gästeliste am Eingang einer Veranstaltung. Wer nicht draufsteht, kommt nicht hinein, egal wie überzeugend er auftritt.

Eine strenge CSP erlaubt nur Inhalte von der eigenen Adresse und keine Skripte, die direkt im HTML stehen. Das macht eingeschleusten Code weitgehend wirkungslos und verhindert nebenbei, dass eine Seite unbemerkt Dritte nachlädt. Einfach wird sie, wenn Seite und Schnittstelle von derselben Adresse kommen.
