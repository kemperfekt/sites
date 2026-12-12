---
title: "Ein geplanter Neuaufbau und 30 Minuten ohne Zertifikat"
date: 2026-12-12
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops", "gitops", "aws-kms", "oidc"]
---

Am 11. Dezember habe ich meinen Cluster planmäßig neu aufgebaut, und danach waren alle
Websites und WuffChat rund 30 Minuten nicht richtig erreichbar. Kaputt gegangen ist
dabei nichts, aber der Fehler hat eine Schwachstelle im Ablauf gezeigt, die wir am
nächsten Tag grundsätzlich behoben haben.

## Kontext

Der Neuaufbau war nötig, weil der Cluster Logs nur noch höchstens 14 Tage aufbewahren
soll (ADR-0021), und diese Einstellung greift erst auf einem neuen Server. Geheimnisse
wie der API-Schlüssel von WuffChat liegen bei mir verschlüsselt in Git, mit SOPS, und
nur der Cluster kann sie entschlüsseln. Nach dem bisherigen Design erzeugte jeder neue
Server dafür ein neues Schlüsselpaar, und ich musste den öffentlichen Teil von Hand
übertragen: per SSH auslesen, in eine Variable bei GitHub eintragen und einen Workflow
starten, der die Geheimnisse neu verschlüsselt.

Genau das ging schief. Der Workflow lief acht Sekunden, nachdem ich die Variable als
gesetzt gemeldet hatte, und verschlüsselte noch für den Schlüssel des alten Servers.
Der neue Cluster konnte das Geheimnis nicht lesen, Flux brach die Auslieferung aller
Anwendungen ab, und ohne Anwendungen gab es auch keine Zertifikate. Bemerkt habe ich es
im Browser, an einer Zertifikatswarnung auf attentionmatters.dev.

## Vorgehen

Behoben war es schnell: Das Protokoll des Workflows nannte den verwendeten Schlüssel,
die Ursache stand nach wenigen Minuten fest, und ein zweiter Lauf hat es repariert, ohne
dass ich am Cluster etwas von Hand ändern musste. Danach haben wir ein Post-Mortem
geschrieben, also eine Aufarbeitung ohne Schuldfrage, bei der es darum geht, warum der
Prozess den Fehler zugelassen hat und nicht, wer ihn gemacht hat. Die Antwort war
ziemlich klar: Drei Handgriffe, auf dem Handy und unter Zeitdruck, tragen früher oder
später einen falschen Wert, und nichts hat geprüft, ob der Schlüssel zum laufenden
Cluster passt.

Daraus sind drei ADRs geworden. Mit ADR-0028 gibt es nur noch einen festen Schlüssel für
die Plattform, den die Pipeline nach jedem Neuaufbau selbst installiert. Der Aufbau gilt
erst als erfolgreich, wenn Flux danach alle Anwendungen wieder als bereit meldet, und
ein neuer Check lässt keine verschlüsselte Datei mehr durch, die für einen anderen
Schlüssel verschlüsselt ist. Mit ADR-0030 liegt dieser Schlüssel selbst versiegelt in
Git, verschlüsselt mit AWS KMS, einem Schlüsseldienst, bei dem jeder Zugriff
protokolliert wird und den nur die Pipeline für den Aufbau benutzen darf. Damit muss ich
auch beim ersten Mal keinen Schlüssel mehr von Hand kopieren. Und mit ADR-0031 meldet
sich auch die Einrichtung der AWS-Grundlagen ohne gespeicherten Zugangsschlüssel an,
über die kurzlebige Anmeldung von GitHub, die schon die übrigen Pipelines nutzen. Weil
diese Rolle sehr weitreichende Rechte hat, wartet jeder Lauf auf meine ausdrückliche
Freigabe per Klick.

## Ergebnis

Ein Neuaufbau ist jetzt zwei Workflow-Läufe, ohne einen einzigen kopierten Wert, und er
ist nur dann grün, wenn die Anwendungen wieder laufen. Ein Ausfall wie am 11. Dezember
wird damit nicht mehr von mir im Browser entdeckt, sondern von der Pipeline verhindert.
Beweisen muss sich das beim nächsten Neuaufbau. Offen aus dem Post-Mortem sind noch ein
Alarm, wenn eine Auslieferung scheitert, und die Frage, ob Websites ohne Geheimnisse
von den übrigen Anwendungen getrennt werden sollten, damit ein einzelnes Geheimnis sie
nicht mehr blockieren kann.
