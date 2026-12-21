---
title: "Mein erster Cluster steht, ohne offene Tür"
description: "Wie fruehlux einen k3s-Cluster auf Hetzner per Terraform-Pipeline aufbaut, mit OIDC statt Cloud-Schlüsseln und Tailscale statt offenem Port."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "tailscale", "oidc"]
---

## Kontext

Ein Server, der niemanden hereinlässt, ist schwer anzugreifen. Für fruehlux sollte der erste {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Cluster komplett aus Code entstehen, angelegt von der Pipeline nach einem Merge und nicht von mir von Hand. Die kleinen, günstigen Servertypen bei Hetzner waren seit Monaten ausverkauft, also haben wir Alternativen in Frankreich und Deutschland verglichen. Ich bin bei Hetzner geblieben, mit einem Server mit 2 CPUs und 4 GB RAM.

## Vorgehen

Wir haben einen Server in Helsinki per {{< g "terraform" >}}Terraform{{< /g >}} angelegt, auf dem beim ersten Start k3s installiert wird, eine schlanke Kubernetes-Distribution. Pull Requests zeigen nur mit Leserechten, was sich ändern würde, und erst nach dem Merge darf die Pipeline schreiben. Gespeicherte Cloud-Schlüssel gibt es dafür nicht: GitHub stellt pro Lauf einen kurzlebigen Ausweis per {{< g "oidc" >}}OIDC{{< /g >}} aus, den AWS und Tailscale prüfen. Budget-Alarme bei AWS und Hetzner melden sich, bevor die Kosten wehtun.

Am wichtigsten war mir, dass der Server keinen offenen Port für die Verwaltung hat und die Firewall nur Ping hereinlässt. Zugang gibt es über Tailscale, ein privates Netz zwischen meinem Handy und dem Server, das der Server von sich aus aufbaut. Änderungen laufen ohnehin über GitHub, Tailscale ist nur zum Nachsehen da und für den Notfall.

## Ergebnis

Am 8. Dezember zeigte `kubectl get nodes` einen Knoten im Zustand `Ready`. Bis dahin brauchte es zugegebenermaßen drei Anläufe: Einmal fehlten Rechte in AWS, einmal hatte GitHub das Format seiner Ausweise für neue Repositories geändert, und einmal fehlte Tailscale eine Angabe. Jedes Mal hat die Pipeline sauber abgebrochen, bevor etwas Falsches entstanden ist, und die Lehren stehen jetzt im {{< g "runbook" >}}Runbook{{< /g >}}. Seitdem heißt eine Änderung ein Pull Request und ein Abriss ein Klick.

An einer Stelle hinkt das Bild vom Haus ohne Tür: Ein solches Haus wäre unbewohnbar. Der Server bleibt trotzdem erreichbar, weil er die Verbindung ins private Netz von sich aus aufbaut und Änderungen über die Pipeline kommen.

**Was ich daraus mitnehme:** Infrastructure as Code mit Terraform in einer Pipeline (Plan bei Pull Request, Apply nach Merge) und OIDC statt gespeicherter Cloud-Keys macht Änderungen nachvollziehbar. Ein Zero-Trust-Zugang über ein Overlay-Netz wie Tailscale ersetzt offene Management-Ports. Die Ersteinrichtung über mehrere Anbieter lässt sich dagegen kaum vorab testen und braucht ein Runbook.
