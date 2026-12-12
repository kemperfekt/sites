---
title: "Weniger Vision, ein Ziel, das ich abschließen kann"
description: "Warum fruehlux nach neun Monaten Pause auf ein kleines MVP schrumpfte: k3s auf Hetzner statt EKS, festgehalten in vier ADRs."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
---

## Kontext

Eine große Vision motiviert, aber sie lässt sich nicht abschließen. Im Februar stand das Fundament von fruehlux: Terraform-State in S3, IAM mit geringsten Rechten, ein Devcontainer und ein ADR-Prozess. Darüber spannte sich eine Vision über fünf Epics, von der Kubernetes-Plattform über KI-Workloads bis zu DORA, NIS2 und ISO 27001 als Policy-as-Code. Dann ruhte das Projekt neun Monate, und beim Wiederaufnehmen stand die ehrliche Frage im Raum, ob ich damit in absehbarer Zeit fertig werde.

## Vorgehen

Mein Ziel ist heute konkreter: fruehlux wird meine eigene Cloud-Plattform, gebaut mit Infrastructure as Code, und darauf laufen meine eigenen Anwendungen. Daraus haben wir vier Entscheidungen abgeleitet, jede als eigener ADR.

ADR-0008 schneidet ein kleines, öffentliches MVP zu: CI mit Sicherheitsprüfungen, Cluster aus Code, GitOps, Observability-Grundlagen und eine öffentliche URL. Die Regulatorik wird ein eigenes, späteres Projekt. ADR-0009 wählt k3s auf einem Hetzner-Server statt EKS, für rund 10 bis 12 Euro im Monat statt dauerhaft über 150 Euro oder ständigem Auf- und Abbauen. ADR-0010 ersetzt die alten Multiple-Choice-Tests, die aufwendig waren und nicht hängen blieben, durch ein Briefing pro Technologie, das ich danach in eigenen Worten erkläre. Und ADR-0011 korrigiert einen Fehler: Die alte Entscheidung beschrieb State-Locking mit DynamoDB, gebaut war aber gar keines, also kommt das Locking jetzt direkt in S3.

## Ergebnis

Aus einer Vision ohne Ende wurde ein MVP mit sechs prüfbaren Punkten und einem Termin, dem Jahreswechsel. Der Rest ist nicht gestrichen, er steht auf der Roadmap unter „später“. Im Nachhinein war die Korrektur in ADR-0011 fast der wichtigste Fund: Dokumentation und Wirklichkeit waren still auseinandergelaufen.

**Was ich daraus mitnehme:** Ein MVP mit wenigen prüfbaren Kriterien schlägt eine Roadmap über viele Epics, weil es sich abschließen lässt. Bei der Wahl der Plattform entscheiden Betriebskosten und Einfachheit (k3s auf einem Server statt Managed Kubernetes) mehr als Größe, und ADRs müssen gegen den gebauten Zustand geprüft werden, nicht nur geschrieben.
