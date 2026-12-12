---
title: "Der Cluster bekommt eine öffentliche Tür"
date: 2026-12-10
draft: false
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "oauth2-proxy"]
---

Bis zum 10. Dezember war mein Cluster von außen nicht erreichbar, die Firewall ließ nur
Ping herein. Seitdem kommen Websites mit eigenem Namen und gültigem Zertifikat aus dem
Internet an, und was noch nicht freigegeben ist, steht hinter einem GitHub-Login.

## Kontext

Auf der Plattform sollen mehrere eigenständige Websites laufen, jede unter ihrer
eigenen Domain: die Projektseiten, meine Homepage und WuffChat. Dafür braucht es drei
Dinge, die wir in ADR-0018 entschieden haben: eine feste Adresse, einen Eingang, der
Anfragen nach Domain verteilt, und Zertifikate für HTTPS. Die Adresse war das
eigentliche Problem, weil sie bei Hetzner am Server hängt und sich mit jedem Neuaufbau
ändert, und der Server wird bei mir regelmäßig neu gebaut, weil Terraform Änderungen an
der Startkonfiguration nur so umsetzt. Jedes Mal hätte ich dann die DNS-Einträge
anpassen müssen und die Seiten wären so lange weg gewesen.

Dazu kam eine zweite Frage: WuffChat kostet bei jeder Nachricht Geld für das
Sprachmodell und war noch im Test. So eine Anwendung soll im Internet stehen, aber
erst einmal nur für mich.

## Vorgehen

Die Adressen sind jetzt eigene Ressourcen in Terraform, sogenannte Primary IPs, die
einen Neuaufbau des Servers überleben und gegen versehentliches Löschen geschützt sind.
Sie kosten im laufenden Betrieb nichts extra. Ein Load Balancer hätte das auch gelöst,
aber für rund 6 Euro im Monat und mit einer zusätzlichen Station, die die echte Adresse
der Besucher verdeckt.

Spannend war die Übernahme der laufenden Adressen. Der erste Plan im Pull Request, also
die Vorschau dessen, was Terraform tun würde, zeigte eine harmlos aussehende Änderung
am Server. Im Code des Hetzner-Providers stand aber, dass er dafür den Server
ausschalten, die Adresse abziehen und versuchen würde, sie zu löschen. Wir haben das
Feld deshalb bewusst von Terraform ignorieren lassen, und die Regel für den Merge war:
Zeigt der Plan irgendeine Änderung am Server, wird nicht gemergt.

Als Eingang nutzen wir Traefik, der bei k3s ohnehin schon mitläuft. Die lange übliche
Standardlösung ingress-nginx wird seit März 2026 nicht mehr gepflegt, und Envoy Gateway
hätte für diese Größe nur Speicher gekostet. Traefik leitet HTTP auf HTTPS um, setzt
auf jeder Route Sicherheits-Header und gibt die echte Besucheradresse weiter, die
WuffChat für seine Limits braucht. Die Zertifikate holt cert-manager von Let's Encrypt
und erneuert sie selbst, sichtbar als normale Kubernetes-Objekte. Jede neue Domain
startet mit einem Test-Zertifikat und wechselt erst danach auf das echte, damit ein
Fehler nicht in die Grenzen von Let's Encrypt läuft.

Für den Schutz unfertiger Anwendungen haben wir in ADR-0019 vier Wege verglichen und
oauth2-proxy gewählt: ein kleiner Dienst vor der Anwendung, der nur mein GitHub-Konto
durchlässt, mit dessen Zwei-Faktor-Anmeldung und ohne ein eigenes Passwort. Eine
Anwendung schaltet ihn mit einer Zeile ein, und freigegeben ist sie, wenn diese Zeile
wieder verschwindet.

## Ergebnis

Am selben Abend lief attentionmatters.dev mit gültigem Zertifikat, attentionmatters.de
leitet dorthin um, und wuffchat.de stand hinter dem Login. Eine neue Website ist seitdem
ein Ordner im Repository und ein DNS-Eintrag, die Plattform selbst ändert sich dafür
nicht mehr. Was die Plattform liefert und was jede Anwendung mitbringen muss, steht
jetzt in einem Plattformvertrag. Die Verwaltung des Clusters bleibt dabei
geschlossen, offen sind nur die Ports für Webseiten.
