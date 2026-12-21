---
title: "Wer räumt hinter den Agenten auf?"
description: "Wie ein Architekt-Agent mit reinem Leserecht alle zwei Wochen Reste, Widersprüche und Lücken in den Repositories findet, und warum am Ende ein Mensch entscheidet."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
---

## Kontext

Wenn Agenten schnell bauen, bleibt schnell etwas liegen. In meinen Projekten schreibt Claude den Code, oft auch spontan zwischendurch, und die CI prüft jede Änderung. Was sie nicht prüft, sind Dinge, für die es keine Regel gibt: ein Experiment, dessen Code nach der Entscheidung noch im Repository liegt, eine README, die einen Knopf beschreibt, den es nicht mehr gibt, oder eine Entscheidung, die angenommen ist und trotzdem noch als Vorschlag markiert ist. Einzeln ist das harmlos, zusammen macht es ein Repository unzuverlässig.

## Vorgehen

Im Unternehmen übernimmt so etwas die interne Revision. Sie baut nichts, sie hat nur Leserechte, prüft regelmäßig von sich aus und legt der Geschäftsleitung einen Bericht vor, die dann entscheidet. Genau so haben wir den Architekt-Agenten angelegt, bewusst strenger, als es ein privates Projekt verlangen würde.

Er prüft alle zwei Wochen und auf Abruf die Repositories mit Code, und zwar nur den Hauptzweig. Was zu einem offenen Issue oder Pull Request gehört, gilt als in Arbeit und ist kein Fund. Fünf Bereiche stehen in seinem Auftrag: Reste, die Trennung von Anwendung und Plattform, widersprüchliche Dokumentation, fehlende Tests und Abweichungen von den gemeinsamen Bausteinen der Projekte.

Das Sprachmodell darf dabei nichts verändern. Es schreibt seinen Bericht in eine Datei, und erst ein getrennter Schritt im Workflow legt daraus ein Issue an. Darin entscheide ich je Fund mit einem Häkchen, und nur was ich freigebe, wird zu einem normalen Issue im betroffenen Projekt. Vorher haben wir messbare Ziele festgelegt: eine Entscheidung binnen 14 Tagen, mindestens 70 Prozent echte Funde und höchstens 15 Minuten Aufwand für mich pro Woche.

## Ergebnis

Der erste Lauf dauerte gut zwei Minuten und brachte fünf Funde, darunter Reste eines abgeschlossenen Experiments und Entscheidungen, deren Status nicht nachgezogen war. Ich habe alle fünf durchgesehen, und alle fünf waren berechtigt. Bei einem dachten wir zuerst, er habe das falsche Repository genannt. Beim zweiten Hinsehen stimmte der Fund, und er galt sogar für ein zweites Repository. Geirrt hatte die Nachprüfung, nicht der Agent. Weil die Funde so eindeutig waren, soll er solche Korrekturen künftig selbst als Pull Request vorschlagen dürfen, mergen werde weiterhin ich. Ob die Trefferquote hält, zeigt der Pilot über drei Berichte.

An einer Stelle hinkt das Bild von der Revision: Sie ist unabhängig von denen, die sie prüft. Hier prüft ein Sprachmodell die Arbeit eines anderen Laufs desselben Modells, und genau deshalb bleibt die Entscheidung bei mir.

**Was ich daraus mitnehme:** Ein Qualitäts-Agent ist eine automatisierte Kontrolle und gehört ans Ende einer Kette: erst eine Regel, dann ein deterministischer Check, und nur für das, was ein Urteil braucht, ein Agent. Mit reinem Leserecht, Vorschlägen statt eigener Änderungen und messbaren Zielen bleibt er ein Human-in-the-Loop-System, das Arbeit abnimmt, ohne Entscheidungen zu übernehmen.
