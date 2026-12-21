---
title: "Architecture Decision Record (ADR)"
description: "Was ist ein Architecture Decision Record? Eine kurze Notiz, die eine Architekturentscheidung mit Kontext, Optionen und Folgen festhält."
match: ["ADR", "ADRs"]
---

Ein Architecture Decision Record, kurz ADR, hält eine Entscheidung fest, die sich später nur schwer ändern lässt: welcher Dienst, welche Datenhaltung, welche Sicherheitsgrenze. Er beschreibt den Kontext, die geprüften Optionen, die Wahl und ihre Folgen, auch die unangenehmen.

Man kann sich einen ADR wie das Protokoll einer Gemeinderatssitzung vorstellen. Wer Jahre später fragt, warum die Straße einspurig ist, findet dort nicht nur den Beschluss, sondern auch die Gründe. Ein ADR wird nie umgeschrieben. Ändert sich die Lage, löst ein neuer ADR den alten ab und verweist auf ihn.

An einer Stelle hinkt das Bild: Ein Gemeinderat stimmt ab. Bei mir schlägt Claude den ADR vor, und meine Freigabe ist die Entscheidung.

In meinen Projekten gehen ADRs der Umsetzung voraus, und jeder Pull Request kann sich auf sie berufen.
