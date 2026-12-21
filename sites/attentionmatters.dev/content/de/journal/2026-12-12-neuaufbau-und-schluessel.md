---
title: "Acht Sekunden zu früh"
description: "Ein Post-Mortem zu SOPS-Secrets im GitOps-Betrieb: Warum ein Handgriff alle Anwendungen stoppte und wie die Pipeline ihn jetzt übernimmt."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
---

Am 11. Dezember habe ich meinen {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Cluster planmäßig neu aufgebaut, und danach waren alle Websites und WuffChat rund 30 Minuten nicht richtig erreichbar. Kaputt gegangen ist nichts, aber der Ausfall hat eine Schwachstelle in unserem Ablauf gezeigt.

## Kontext

Geheimnisse wie der API-Schlüssel von WuffChat liegen bei mir verschlüsselt in Git, mit {{< g "sops" >}}SOPS{{< /g >}}, und nur der Cluster kann sie entschlüsseln. Bisher erzeugte jeder neue Server dafür ein eigenes Schlüsselpaar. Den öffentlichen Teil musste ich von Hand übertragen: per SSH auslesen, bei GitHub als Variable eintragen und einen Workflow starten, der die Geheimnisse neu verschlüsselt.

Das ist, als würde man nach jedem Umzug ein neues Türschloss einbauen und den Schlüssel per Post an alle Mitbewohner schicken. Genau dabei ging es schief. Der Workflow lief acht Sekunden, nachdem ich die Variable gesetzt hatte, und verschlüsselte noch für den alten Server. Der neue Cluster konnte das Geheimnis nicht lesen, {{< g "flux" >}}Flux{{< /g >}} brach deshalb die Auslieferung aller Anwendungen ab, und ohne Anwendungen gab es auch keine Zertifikate. Bemerkt habe ich es erst an einer Zertifikatswarnung im Browser.

## Vorgehen

Die Reparatur ging schnell, weil das Protokoll des Workflows den verwendeten Schlüssel nannte und ein zweiter Lauf genügte. Danach haben wir ein {{< g "post-mortem" >}}Post-Mortem{{< /g >}} geschrieben, also eine Aufarbeitung ohne Schuldfrage, die klärt, warum der Prozess den Fehler zugelassen hat. Die Antwort war eindeutig: Drei Handgriffe auf dem Handy und unter Zeitdruck gehen früher oder später schief, und nichts prüfte, ob der Schlüssel zum laufenden Cluster passt.

Daraus wurden drei {{< g "adr" >}}ADRs{{< /g >}}. Es gibt jetzt nur noch einen festen Schlüssel für die Plattform, den die Pipeline nach jedem Neuaufbau selbst installiert. Dieser Schlüssel liegt versiegelt in Git, verschlüsselt mit AWS KMS, und nur die Pipeline darf ihn benutzen. Ein neuer Check lässt keine Datei mehr durch, die für einen anderen Schlüssel verschlüsselt ist, und der Neuaufbau gilt erst als erfolgreich, wenn Flux alle Anwendungen wieder als bereit meldet.

## Ergebnis

Ein Neuaufbau besteht jetzt aus zwei Workflow-Läufen ohne einen einzigen kopierten Wert, und er ist nur dann grün, wenn die Anwendungen wieder laufen. Ob das trägt, zeigt der nächste Neuaufbau. Offen ist noch ein Alarm, wenn eine Auslieferung scheitert.

An einer Stelle hinkt das Bild vom Türschloss: Ein Schlüssel, der zu spät ankommt, lässt einen nur vor der Tür stehen. Hier hat er gleich die Auslieferung aller Anwendungen angehalten.

**Was ich daraus mitnehme:** Manuelle Schritte im Secrets Management sind ein Betriebsrisiko, auch wenn sie gut dokumentiert sind. In einem {{< g "gitops" >}}GitOps{{< /g >}}-Setup mit SOPS sollte die Pipeline den Schlüssel selbst bereitstellen, verschlüsselte Dateien gegen den aktiven Schlüssel prüfen und einen Health Check der Anwendungen als Erfolgskriterium haben. Ein Blameless Post-Mortem macht solche Prozesslücken sichtbar, statt nur den einzelnen Fehler zu beheben.
