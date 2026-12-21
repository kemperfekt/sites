---
title: "OpenID Connect (OIDC)"
description: "Was ist OIDC in CI-Pipelines? Ein Verfahren, mit dem sich eine Pipeline ohne gespeicherten Schlüssel bei einem Cloud-Anbieter anmeldet."
match: ["OIDC"]
---

OpenID Connect, kurz OIDC, ist ein Standard für Identitäten. In CI-Pipelines erlaubt er, dass sich ein Workflow bei einem Cloud-Anbieter anmeldet, ohne dass irgendwo ein dauerhafter Schlüssel gespeichert ist. Die Pipeline erhält für jeden Lauf ein kurzlebiges, signiertes Token, und der Anbieter prüft, aus welchem Repository und von welchem Branch es stammt.

Das ist wie ein Besucherausweis an der Pforte. Statt einen Generalschlüssel zu verteilen, ruft die Pforte beim Gastgeber an, prüft die Einladung und gibt einen Ausweis aus, der am Abend verfällt.

Weil nichts Dauerhaftes existiert, kann auch nichts dauerhaft gestohlen werden. Die Rechte hängen an einer Rolle mit engen Bedingungen.

An einer Stelle hinkt das Bild: Die Pforte muss dem Gastgeber vertrauen. Bei OIDC ist dieser Vertrauensanker die einmal eingerichtete Verbindung zwischen GitHub und dem Anbieter.
