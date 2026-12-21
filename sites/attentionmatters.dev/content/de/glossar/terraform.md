---
title: "Terraform"
description: "Was ist Terraform? Ein Werkzeug für Infrastructure as Code, das Server, Netze und Dienste aus Konfigurationsdateien anlegt."
match: ["Terraform"]
---

Terraform beschreibt Infrastruktur als Code: Server, Netzwerke, Firewall-Regeln und Zugänge stehen in Textdateien. Terraform vergleicht diese Beschreibung mit dem, was beim Anbieter existiert, zeigt die Differenz als Plan und setzt sie nach Freigabe um.

Das ähnelt einem Bauplan mit Stückliste. Der Bauleiter sieht vor dem ersten Handgriff, was neu entsteht, was umgebaut und was abgerissen wird. Ohne Plan entsteht ein Haus, das niemand mehr genau beschreiben kann.

Terraform merkt sich den aktuellen Stand in einer State-Datei. Sie gehört nicht ins Repository, sondern in einen geschützten Speicher, weil sie sensible Werte enthalten kann.

An einer Stelle hinkt das Bild: Ein Haus baut man einmal. Bei fruehlux entsteht der ganze Cluster nach Bedarf neu aus demselben Plan, ohne Handarbeit.
