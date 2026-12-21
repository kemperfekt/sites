---
title: "Ein Chat ohne Framework"
description: "Warum die Chat-Oberfläche von WuffChat aus statischem HTML ohne Build-Schritt besteht, mit strenger Content Security Policy."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "frontend", "adr", "sicherheit", "csp"]
---

## Kontext

Eine Oberfläche, die nur Nachrichten hin und her schickt, braucht kein Framework, so wie ein Briefkasten keinen Gabelstapler braucht. Aus V2 gab es ein React-Frontend, das aber für die alte Zustandsmaschine gebaut war, mit npm, einem Build-Schritt und eigenen Abhängigkeiten, die man aktuell halten muss. V3 hat nur noch eine Schnittstelle: Nachricht schicken, Antwort bekommen.

## Vorgehen

Ich habe mich deshalb für eine neue, möglichst schlanke Oberfläche entschieden ([ADR-010](https://github.com/kemperfekt/dogbot/blob/main/docs/adr/ADR-010-lean-chat-ui.md)): eine statische Seite aus HTML, CSS und einfachem JavaScript, ohne Framework, ohne npm und ohne Build-Schritt.

Die Seite liefert die Chat-API selbst aus, aus demselben Container. Damit gibt es keine zweite Auslieferung und keine Freigaben zwischen verschiedenen Domains. Im Browser liegt nur die Kennung des Gesprächs, der Verlauf bleibt auf dem Server. Antworten erscheinen als reiner Text, nie als HTML, und eine strenge {{< g "content-security-policy" >}}Content Security Policy{{< /g >}} erlaubt nur Inhalte von der eigenen Adresse.

## Ergebnis

Am Morgen des 11. Dezember war die Seite fertig, mit hellem und dunklem Modus und für das Smartphone ausgelegt. Tests prüfen, dass das Skript nur mit der eigenen Schnittstelle spricht und keine Schlüssel in den ausgelieferten Dateien stehen. Es gibt keine Frontend-Toolchain, die gepflegt oder auf Sicherheitslücken geprüft werden muss.

Der Preis steht im {{< g "adr" >}}ADR{{< /g >}}: Mit einfachem JavaScript bleibt die Oberfläche bei Nachrichtenliste, Eingabe und Hinweisen. Alles Aufwendigere bräuchte eine neue Entscheidung.

An einer Stelle hinkt das Bild: Ein Briefkasten bleibt ein Briefkasten. Eine Oberfläche wächst mit ihren Wünschen, und ab einer gewissen Größe lohnt sich ein Framework doch. Darüber entscheidet dann ein neuer ADR.

**Was ich daraus mitnehme:** Vanilla JavaScript ohne Build-Schritt senkt Angriffsfläche und Wartungsaufwand, solange die Oberfläche klein bleibt. Wenn API und Frontend aus demselben Origin kommen, entfallen CORS-Freigaben, und eine strenge Content Security Policy wird einfach.
