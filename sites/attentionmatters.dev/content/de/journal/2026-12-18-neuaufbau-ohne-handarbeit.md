---
title: "Ein Schlüssel, den niemand mehr kopiert"
description: "Wie wir den Neuaufbau des fruehlux-Clusters automatisiert haben: ein fester SOPS-Schlüssel für die Plattform, versiegelt mit AWS KMS, eingespielt von der Pipeline."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "postmortem"]
---

## Kontext

Am 11. Dezember war nach einem geplanten Neuaufbau des Clusters rund eine halbe Stunde lang keine meiner Seiten erreichbar. Bemerkt habe ich es an einer Zertifikatswarnung im Browser. Die Ursache war ein einziger Wert, den ich von Hand kopiert hatte.

Die Secrets der Anwendungen liegen bei fruehlux verschlüsselt im Repository, und {{< g "flux" >}}Flux{{< /g >}} entschlüsselt sie im Cluster mit {{< g "sops" >}}SOPS{{< /g >}}. Bisher erzeugte jeder neue Server dafür einen eigenen Schlüssel. Nach jedem Neuaufbau musste ich ihn deshalb per SSH auslesen, in GitHub eintragen und alles neu verschlüsseln lassen. Am Handy und unter Zeitdruck ging dabei ein alter Wert durch, Flux konnte nichts entschlüsseln und rollte keine einzige App aus.

## Vorgehen

Das war, als müsste ein Hotel nach jeder Renovierung alle Zimmerschlüssel neu prägen und an der Rezeption von Hand verteilen. Zuerst haben wir ein {{< g "post-mortem" >}}Postmortem{{< /g >}} geschrieben, und zwar ohne Schuldfrage. Die direkte Ursache war der alte Wert. Die eigentliche Ursache war, dass ein Mensch einen Wert kopieren musste und niemand prüfte, ob er zum Cluster passt.

Danach haben wir die Optionen abgewogen. Bleibt der Schlüssel pro Server, muss nach jedem Neuaufbau neu verschlüsselt werden. Gibt es dagegen einen festen Schlüssel für die Plattform, stellt sich die Frage, wo er sicher liegt. Ein GitHub-Secret ist bei kleinen Plattformen üblich. Ich hätte ihn aber einmal von Hand einfügen müssen, und Zugriffe darauf werden nicht protokolliert. Deshalb habe ich mich für AWS KMS entschieden: Der Schlüssel liegt versiegelt im Repository, nur die Apply-Rolle der Pipeline darf ihn entsiegeln, und jeder Zugriff steht in CloudTrail. Der Vertrauensanker ist die {{< g "oidc" >}}OIDC{{< /g >}}-Verbindung zwischen GitHub und AWS, die es ohnehin schon gab.

Unterwegs fiel uns die nächste Handarbeit auf. Der AWS-Bootstrap brauchte für jeden Lauf einen temporären Zugriffsschlüssel, und am Handy habe ich dabei ID und Geheimnis vertauscht (zugegebenermaßen viermal). Heute läuft auch er über eine OIDC-Rolle und startet erst nach meiner Freigabe.

## Ergebnis

Ein Neuaufbau ist jetzt ein Klick auf *Destroy* und einer auf *{{< g "terraform" >}}Terraform{{< /g >}}*. Die Pipeline spielt den Schlüssel über Tailscale in den Cluster ein und ist erst grün, wenn Flux alle Bausteine als bereit meldet. Beim ersten Test war sie rot, und zwar wegen eines Login-Bausteins, den keine App mehr nutzte. Die neue Prüfung hat ihn sichtbar gemacht, also haben wir ihn entfernt.

An einer Stelle hinkt das Bild vom Hotel: Dort reicht ein Generalschlüssel im Safe. Bei fruehlux liegt der feste Schlüssel versiegelt im Repository, und nur die Pipeline darf das Siegel öffnen.

**Was ich daraus mitnehme:** Jeder Wert, den ein Mensch bei einem Deployment kopiert, ist ein Fehler mit Ansage. Secrets Management mit einem festen, per KMS versiegelten Schlüssel und eine Readiness-Prüfung im Deployment ersetzen diese Handarbeit, und ein Secret Zero bleibt nur dort, wo ohnehin schon Vertrauen besteht, etwa bei OIDC.
