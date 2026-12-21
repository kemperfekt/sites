---
title: "Der Cluster bekommt eine öffentliche Tür"
description: "Wie fruehlux mit Primary IPs, Traefik, cert-manager und oauth2-proxy Websites mit HTTPS öffnet, und warum ein harmloser Terraform-Plan fast den Server gestoppt hätte."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy", "terraform"]
---

## Kontext

Eine Adresse, die sich bei jedem Neuaufbau ändert, taugt nicht als Eingang, so wenig wie eine Hausnummer, die sich bei jedem Umbau ändert: Dann findet kein Briefträger mehr hin. Bis zum 10. Dezember war mein Cluster von außen nicht erreichbar, und nun sollten mehrere Websites mit eigener Domain darauf laufen. Dafür brauchte es laut ADR-0018 eine feste Adresse, einen Eingang, der Anfragen nach Domain verteilt, und Zertifikate für HTTPS. Bei Hetzner hängt die Adresse aber am Server, und der wird bei mir regelmäßig neu gebaut. Dazu kam WuffChat, das bei jeder Nachricht ein Sprachmodell aufruft und erst einmal nur für mich erreichbar sein sollte.

## Vorgehen

Die Adressen sind jetzt eigene Ressourcen in {{< g "terraform" >}}Terraform{{< /g >}}, sogenannte Primary IPs, die einen Neuaufbau überleben und gegen Löschen geschützt sind. Ein Load Balancer hätte das auch gelöst, aber mit einem zusätzlichen Baustein und verdeckter Besucheradresse.

Heikel war die Übernahme der laufenden Adressen. Der Terraform-Plan im Pull Request zeigte eine harmlos aussehende Änderung am Server, doch im Code des Hetzner-Providers stand, dass er dafür den Server ausschalten und die Adresse abziehen würde. Wir haben das Feld deshalb bewusst ignorieren lassen, und die Merge-Regel lautete: Zeigt der Plan irgendeine Änderung am Server, wird nicht gemergt.

Als Eingang nutzen wir Traefik, das bei k3s ohnehin mitläuft, weil ingress-nginx seit März 2026 nicht mehr gepflegt wird. Traefik leitet auf HTTPS um, setzt Sicherheits-Header und gibt die echte Besucheradresse weiter. Die Zertifikate holt cert-manager von Let's Encrypt, und jede neue Domain startet mit einem Test-Zertifikat, damit ein Fehler nicht in die Limits läuft. Unfertige Anwendungen schützt oauth2-proxy (ADR-0019), der nur mein GitHub-Konto mit Zwei-Faktor-Anmeldung durchlässt und sich mit einer Zeile ein- und ausschalten lässt.

## Ergebnis

Am selben Abend lief attentionmatters.dev mit gültigem Zertifikat, und wuffchat.de stand hinter dem Login. Eine neue Website ist seitdem ein Ordner im Repository und ein DNS-Eintrag, und ein Plattformvertrag beschreibt, was die Plattform liefert und was jede Anwendung mitbringen muss. Die Verwaltung des Clusters bleibt geschlossen.

An einer Stelle hinkt das Bild von der Haustür: Eine Tür ist offen oder zu. Hier entscheidet der Eingang für jede Domain einzeln, wer hineindarf, und die Verwaltung des Clusters hat gar keine Tür nach außen.

**Was ich daraus mitnehme:** Ein Terraform-Plan zeigt, was sich ändert, aber nicht immer, was der Provider dafür tut. Bei zustandsbehafteten Ressourcen gehört ein Blick in den Provider-Code und eine harte Merge-Regel dazu. Für Ingress auf einem kleinen Cluster reichen Traefik, cert-manager mit Staging-Zertifikaten und oauth2-proxy als Zugangsschutz.
